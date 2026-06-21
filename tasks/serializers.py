from rest_framework import serializers
from. import models

class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default = serializers.CurrentUserDefault())
    owner_username = serializers.ReadOnlyField(source = 'owner.username')

    class Meta:
        model = models.Task
        fields = [
            'id','title','description','completed','priority',
            'owner','created_at','updated_at','owner_username'
        ]