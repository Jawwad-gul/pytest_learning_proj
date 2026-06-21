import pytest
from django.core.exceptions import ValidationError
from tasks.models import Task


pytestmark = pytest.mark.django_db

def test_task_title(user):
    task = Task.objects.create(title = 'Finish Homewwork dawg',owner = user)
    assert str(task) == 'Finish Homewwork dawg'

def test_task_default(user):
    task = Task.objects.create(title='Default User',owner = user)
    assert task.completed == False
    assert task.priority == Task.Priority.MEDIUM

def test_task_oredering(user):
    task1 = Task.objects.create(title = 'older Task',owner = user)
    task2= Task.objects.create(title = 'NewrTask',owner = user)

    tasks = Task.objects.all()
    assert list(tasks)  == [task2,task1]

def test_taskTitle_whitespacing(user):
    invalid_task = Task(title=' ',owner=user)

    with pytest.raises(ValidationError) as exc_info:
        invalid_task.full_clean()

    assert "Titles can't be empty" in str(exc_info.value)