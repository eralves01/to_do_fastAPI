from http import HTTPStatus
from fastapi import HTTPException
from to_do_fastapi.users.schemas import UserSchema
from to_do_fastapi.users.interfaces import UserRepositoryProtocol


def create_user_service(repo: UserRepositoryProtocol, user_data: UserSchema):
    user = repo.get_user_by_name_or_email(user_data.name, user_data.email)
    if user:
        if user.name == user_data.name:
            raise HTTPException(
                status_code=HTTPStatus.CONFLICT, detail="Name already exists"
            )
        elif user.email == user_data.email:
            raise HTTPException(
                status_code=HTTPStatus.CONFLICT, detail="Email already exists"
            )
        
    return repo.create_user(user_data)


def list_users_service(repo: UserRepositoryProtocol, skip: int = 0, limit: int = 100):
    return repo.list_users(skip, limit)

def get_user_by_id(repo: UserRepositoryProtocol, id: int):
    user = repo.get_user_by_id(id)
    if not user:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")
    return user


def update_user_service(repo: UserRepositoryProtocol, user_id: int, user_data: UserSchema):
    db_user = repo.update_user(user_id, user_data)
    if not db_user:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")
    return db_user


def delete_user_service(repo: UserRepositoryProtocol, user_id: int):
    db_user = repo.delete_user(user_id)
    if not db_user:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")
    return db_user
