from rest_framework import serializers
from .models import Document, Task

class TaskSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source="get_status_display", read_only=True)
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ["created_at"]

class DocumentSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source="get_status_display", read_only=True)
    kind_label = serializers.CharField(source="get_kind_display", read_only=True)
    tasks = TaskSerializer(many=True, read_only=True)
    class Meta:
        model = Document
        fields = "__all__"
        read_only_fields = ["reg_number", "created_at"]
