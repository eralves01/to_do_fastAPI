from http import HTTPStatus
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select

from to_do_fastapi.common.security import create_access_token, verify_password
from to_do_fastapi.db.base import get_session
from to_do_fastapi.auth.schemas import Token
from to_do_fastapi.users.models import User

router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/token', status_code=HTTPStatus.CREATED, response_model=Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session = Depends(get_session)
):
    user = session.scalar(select(User).where(User.email == form_data.username))

    print(user)

    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )
    
    if not verify_password(plain_password=form_data.password, hashed_password=user.password):
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password'
        )
    
    access_token = create_access_token(data_payload={'sub': user.email})

    return {'access_token': access_token, 'token_type': 'Bearer'}