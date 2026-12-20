from django.contrib import admin
from .models import Document, Task
@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("reg_number", "subject", "kind", "status", "doc_date")
    search_fields = ("reg_number", "subject", "author")
    list_filter = ("kind", "status")
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "document", "assignee", "due_date", "status")
    list_filter = ("status",)
