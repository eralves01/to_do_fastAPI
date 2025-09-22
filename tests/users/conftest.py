import pytest
from to_do_fastapi.users.models import User

@pytest.fixture
def make_user(db_session):
    def _make_user(name="test", email="test@test.com", password="pass"):
        user = User(name=name, email=email, password=password)
        db_session.add(user)
        db_session.commit()
        db_session.refresh(user)
        return user
    return _make_user

@pytest.fixture
def make_users(db_session):
    def _make_users(users_data):
        users = []
        for data in users_data:
            user = User(**data)
            db_session.add(user)
            users.append(user)
        db_session.commit()
        for user in users:
            db_session.refresh(user)
        return users
    return _make_users
