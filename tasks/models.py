from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError

def whitespace_validation(value):
    if not value or value.strip() == '':
        raise ValidationError("Titles can't be empty")
    
class Task(models.Model):
    class Priority(models.IntegerChoices):
        LOW = 1,'Low'
        MEDIUM = 2, 'Medium'
        HIGH = 3, 'High'

    title = models.CharField(max_length=255,validators=[whitespace_validation])
    description  = models.TextField(blank=True, default='')
    completed = models.BooleanField(default=False)
    priority = models.IntegerField(choices=Priority.choices,default=Priority.MEDIUM)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='tasks')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(fields=['owner','title'], name='unique_owner_task_title')
        ]

    def __str__(self):
        return self.title