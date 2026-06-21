import pytest

from rest_framework.test import APIClient

@pytest.fixture
def user(django_user_model):
    return django_user_model.objects.create_user(
        username = 'testuser1',
        password = 'testpassword1'
    )

@pytest.fixture
def other_user(django_user_model):

    return django_user_model.objects.create_user(
        username= 'otheruser',
        password = 'otherpassword'
    )
@pytest.fixture
def api_client():
    """unauthenticated user"""
    return APIClient()

@pytest.fixture
def auth_client(api_client,user):
    api_client.force_authenticate(user)
    return api_client