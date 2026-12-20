from django.test import TestCase
from .models import Document, Task

class DocumentModelTests(TestCase):
    def test_document_gets_registration_number(self):
        document = Document.objects.create(subject="Тестовый документ")
        self.assertTrue(document.reg_number.startswith("DF-"))

    def test_task_is_linked_to_document(self):
        document = Document.objects.create(subject="Приказ")
        task = Task.objects.create(document=document, title="Подготовить ответ", assignee="Иванов")
        self.assertEqual(document.tasks.count(), 1)
        self.assertEqual(task.status, Task.Status.NEW)
