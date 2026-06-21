from rest_framework import status
from tasks.models import Task
from rest_framework import status

import pytest


pytestmark = pytest.mark.django_db

def test_create(auth_client):
    payload = {
        'title': 'Django app',
        'description':'Use DRF and pytest',
        'priority' : 3,
    }
    response = auth_client.post('/api/tasks/',payload,format='json') 

    assert response.status_code == status.HTTP_201_CREATED

    assert response.data['owner_username'] == 'testuser1'
    assert response.data['title'] == payload['title']
    assert response.data['priority'] == payload['priority']
    assert response.data['completed'] is False


def test_retrieve(auth_client):
    """
    trying to get all tasks using client thats doesn't have permissions"""
    
    response= auth_client.get('/api/tasks/',format='json')
    
    assert response.status_code == status.HTTP_200_OK

def test_retrieve_single(auth_client, user):
    payload = {
        'title':'go to work',
        'owner':user
    }

    task = Task.objects.create(**payload)
    response = auth_client.get(f'/api/tasks/{task.id}/')

    assert response.status_code == status.HTTP_200_OK
    assert payload['title'] == task.title
    assert payload['title'] ==  response.data['title']
    
def test_delete_task(auth_client, user):

    payload = {
        'title':'task to be deleted',
        'owner':user
    }

    task = Task.objects.create(**payload)

    response = auth_client.delete(f'/api/tasks/{task.id}/')
    assert response.status_code == status.HTTP_204_NO_CONTENT

    assert Task.objects.filter(id=task.id).count() == 0
    assert not Task.objects.filter(id=task.id).exists()

def test_update_task(auth_client,user):
    payload = {
        'title':'default title',
        'owner':user
    }

    task = Task.objects.create(**payload)
    payload_updated = {
        'title': 'updated title'
    }

    response = auth_client.put(f'/api/tasks/{task.id}/',payload_updated,format='json')    
    assert response.status_code == status.HTTP_200_OK
    assert response.data['title'] != payload['title']
    assert response.data['title'] == payload_updated['title']


# --------------------------------------------------------------------------------------------------------------------#
#                                              Failure Tests 
# --------------------------------------------------------------------------------------------------------------------#

def test_unauthUserAccess(api_client,user):
    """
    unauthrized user doesn't have access
    """

    response = api_client.get('/api/tasks/',format='json')
    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_fetchOtherUserData(api_client,user,other_user):

    """
    Fetching other user's tasks
    """
    payload1  = {
        'title':'task owned by user',
        'owner':user
        }
    
    task = Task.objects.create(**payload1)
    api_client.force_authenticate(user=other_user)

    response = api_client.get(f'/api/tasks/{task.id}/')

    assert response.status_code == status.HTTP_404_NOT_FOUND



    
def test_fetchUnOwnedData(user,other_user,api_client):
    Task.objects.create(title='task owned by user',owner = user)
    Task.objects.create(title= 'task owned by anotheruser',owner = other_user)


    api_client.force_authenticate(user=user)

    response = api_client.get('/api/tasks/')
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['title'] == 'task owned by user'






def test_create_with_missing_field(auth_client,user):
    response = auth_client.post("/api/tasks/",{'description':'task description'}) # owner left on purpose
    
    assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.parametrize(
    'invalid_payload,error_key',[
        ({'title':'A'*256,'priority':2},'title'), # wrong title
        ({'title':'Valid title','priority':999},'priority') # wrong priority
    ]
)
def test_false_values_for_title_priority(auth_client,invalid_payload,error_key):
    """
    Tests with false values of title and priority
    """
    
    response = auth_client.post('/api/tasks/',invalid_payload,format='json')

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert error_key in response.data


def test_duplicate_titles_per_user(auth_client,user,):

    payload1 = {
        'title':'same Title',
        'owner' :user
    }

    response1 = auth_client.post('/api/tasks/',payload1)
    response2 = auth_client.post('/api/tasks/',payload1)

    assert response2.status_code == status.HTTP_400_BAD_REQUEST

