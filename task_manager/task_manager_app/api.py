"""
REST API views using Django REST Framework.
"""

from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Project CRUD operations.
    GET    /api/projects/          - List all projects
    POST   /api/projects/          - Create project
    GET    /api/projects/{id}/     - Get single project
    PUT    /api/projects/{id}/     - Update project
    DELETE /api/projects/{id}/     - Delete project
    """

    queryset = Project.objects.all()
    serializer_class = ProjectSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Task CRUD operations.
    GET    /api/tasks/       - List all tasks
    POST   /api/tasks/       - Create task
    GET    /api/tasks/{id}/  - Get single task
    PUT    /api/tasks/{id}/  - Update task
    DELETE /api/tasks/{id}/  - Delete task
    """

    queryset = Task.objects.select_related("project").all()
    serializer_class = TaskSerializer
    filter_backends = [SearchFilter]
    search_fields = ["title", "status", "project__name"]
