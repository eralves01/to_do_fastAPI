from http import HTTPStatus

import pytest

from to_do_fastapi.users.models import User

def test_create_user_success(client):
    user = {"name": "test", "email": "test@test.com", "password": "pass"}
    response = client.post("/users", json=user)
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        "id": 1,
        "name": "test",
        "email": "test@test.com",
    }

@pytest.mark.parametrize("payload,missing_field", [
    ({"email": "test@test.com", "password": "pass"}, "name"),
    ({"name": "test", "password": "pass"}, "email"),
    ({"name": "test", "email": "test@test.com"}, "password"),
])
def test_create_user_fail_empty_name(client, payload, missing_field):
    response = client.post('/users', json=payload)
    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY
    errors = [err["loc"][-1] for err in response.json()["detail"]]
    assert missing_field in errors

@pytest.mark.parametrize('payload,conflict_field', [
    ({"name": "test", "email": "maria@email.com", "password": "pass"}, 'Name'),
    ({"name": "maria", "email": "test@email.com", "password": "pass"}, 'Email')
])
def test_create_user_fail_conflict_name(client, make_user, payload, conflict_field):
    make_user(name='test', email='test@email.com', password='pass')

    response = client.post('/users', json=payload)

    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {"detail": f"{conflict_field} already exists"}






