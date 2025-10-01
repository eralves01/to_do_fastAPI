from http import HTTPStatus
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select

from to_do_fastapi.auth.services import authenticate_user, create_token_for_user
from to_do_fastapi.db.base import get_session
from to_do_fastapi.auth.schemas import Token
from to_do_fastapi.users.models import User

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/token', status_code=HTTPStatus.CREATED, response_model=Token)
def get_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session = Depends(get_session)
):
    user = authenticate_user(session=session, email=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )
    
    access_token = create_token_for_user(user=user)

    return {'access_token': access_token, 'token_type': 'Bearer'}