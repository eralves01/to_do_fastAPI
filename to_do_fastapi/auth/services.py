from sqlalchemy import select
from sqlalchemy.orm import Session
from to_do_fastapi.auth.security import create_access_token, verify_password
from to_do_fastapi.users.models import User


def authenticate_user(session: Session, email: str, password: str) -> User | None:
    user = session.scalar(select(User).where(User.email == email))
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user

def create_token_for_user(user: User) -> str:
    return create_access_token(data_payload={"sub": user.email})