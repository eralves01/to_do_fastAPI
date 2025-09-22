from http import HTTPStatus

from to_do_fastapi.users.models import User


def test_update_user_success(client, make_user):
    user = make_user(name='test', email='test@email.com', password='pass')

    new_info_user = {'name': 'maria', 'email': 'maria@email.com', 'password': '123'}

    response = client.put(f'/users/{user.id}', json=new_info_user)

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': user.id,
        'name': 'maria',
        'email': 'maria@email.com'
    }

def test_update_user_fail_not_found(client):
    new_info_user = {'name': 'maria', 'email': 'maria@email.com', 'password': '123'}
    response = client.put(f'/users/{1}', json=new_info_user)

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}