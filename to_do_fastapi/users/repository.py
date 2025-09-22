from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from to_do_fastapi.common.security import get_password_hash
from to_do_fastapi.users.interfaces import UserRepositoryProtocol
from to_do_fastapi.users.models import User
from to_do_fastapi.users.schemas import UserSchema

class SQLAlchemyUserRepository(UserRepositoryProtocol):
    def __init__(self, session: Session):
        self.session = session

    def get_user_by_id(self, user_id) -> Optional[User]:
        return self.session.scalar(select(User).where(User.id == user_id))
    
    def get_user_by_name_or_email(self, name, email) -> Optional[User]:
        return self.session.scalar(select(User).where((User.name == name) | (User.email == email)))
    
    def list_users(self, skip = 0, limit = 100) -> List[User]:
        return self.session.scalars(select(User).offset(skip).limit(limit)).all()
    
    def create_user(self, user_data):
        db_user = User(
            name = user_data.name,
            email = user_data.email,
            password = get_password_hash(user_data.password),
        )
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)

        return db_user

    def update_user(self, user_id: int, user_data: UserSchema) -> User:
        db_user = self.get_user_by_id(user_id)
        if not db_user:
            return None

        db_user.name = user_data.name
        db_user.email = user_data.email
        db_user.password = get_password_hash(user_data.password)
        try:
            self.session.commit()
            self.session.refresh(db_user)
            return db_user
        except IntegrityError:
            self.session.rollback()
            raise 

    def delete_user(self, user_id: int) -> Optional[User]:
        db_user = self.get_user_by_id(user_id)
        if not db_user:
            return None
        self.session.delete(db_user)
        self.session.commit()
        return db_user