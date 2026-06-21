from rest_framework.viewsets import ModelViewSet
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwner
from rest_framework.permissions import IsAuthenticated

class TaskViewset(ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsOwner,IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)
    
    def perform_create(self, serializer):
        return serializer.save(owner = self.request.user)