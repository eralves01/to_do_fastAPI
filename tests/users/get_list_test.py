from http import HTTPStatus

from to_do_fastapi.users.models import User


def test_list_all_users(client, make_user):
    user1 = make_user(name='joao', email='joao@email.com', password='pass')
    user2 = make_user(name='maria', email='maria@email.com', password='pass')

    response = client.get('/users')

    data = response.json()

    assert response.status_code == HTTPStatus.OK
    assert 'users' in data
    assert len(data['users']) == 2
    assert data['users'][0]['email'] == 'joao@email.com'
    assert data['users'][1]['email'] == 'maria@email.com'

def test_list_all_users_list_empty(client):
    response = client.get('/users')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': []}