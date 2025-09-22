from http import HTTPStatus

from to_do_fastapi.users.models import User


def test_delete_user_success(client, make_user):
    user = make_user(name='test', email='test@email.com', password='pass')

    response = client.delete(f'/users/{user.id}')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': user.id,
        'name': 'test',
        'email': 'test@email.com'
    }

def test_delete_user_fail_not_found(client):
    response = client.delete(f'/users/{1}')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}