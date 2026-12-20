from rest_framework import viewsets, filters
from .models import Document, Task
from .serializers import DocumentSerializer, TaskSerializer

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().prefetch_related("tasks")
    serializer_class = DocumentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["reg_number", "subject", "author"]
    ordering_fields = ["doc_date", "created_at", "subject"]

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.select_related("document").all()
    serializer_class = TaskSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "assignee", "document__reg_number"]
