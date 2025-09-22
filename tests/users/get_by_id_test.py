from http import HTTPStatus

from to_do_fastapi.users.models import User


def test_get_user_by_id(client, make_user):
    user = make_user(name='test', email='test@email.com', password='pass')

    response = client.get(f'/users/{user.id}')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': user.id,
        'name': user.name,
        'email': user.email
    }

def test_get_user_by_id_not_found(client):
    response = client.get(f'/users/{1}')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}