from http import HTTPStatus
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from to_do_fastapi.db.base import get_session
from to_do_fastapi.users.schemas import UserList, UserSchema, UserPublic
from to_do_fastapi.users import services
from to_do_fastapi.users.repository import SQLAlchemyUserRepository
from to_do_fastapi.users.interfaces import UserRepositoryProtocol

router = APIRouter(prefix="/users", tags=["users"])


def get_user_repository(session: Session = Depends(get_session)) -> UserRepositoryProtocol:
    return SQLAlchemyUserRepository(session)


@router.post("/", status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema, repo: UserRepositoryProtocol = Depends(get_user_repository)):
    return services.create_user_service(repo, user)


@router.get("/", status_code=HTTPStatus.OK, response_model=UserList)
def list_all_users(skip: int = 0, limit: int = 100, repo: UserRepositoryProtocol = Depends(get_user_repository)):
    return {"users": services.list_users_service(repo, skip, limit)}

@router.get("/{id}", status_code=HTTPStatus.OK, response_model=UserPublic)
def get_user_by_id(id: int, repo: UserRepositoryProtocol = Depends(get_user_repository)):
    return services.get_user_by_id(repo, id)


@router.put("/{id}", status_code=HTTPStatus.OK, response_model=UserPublic)
def update_user(id: int, user: UserSchema, repo: UserRepositoryProtocol = Depends(get_user_repository)):
    return services.update_user_service(repo, id, user)


@router.delete("/{id}", status_code=HTTPStatus.OK, response_model=UserPublic)
def delete_user(id: int, repo: UserRepositoryProtocol = Depends(get_user_repository)):
    return services.delete_user_service(repo, id)
