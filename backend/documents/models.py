from django.db import models
from django.utils import timezone

class Document(models.Model):
    class Kind(models.TextChoices):
        INCOMING = "incoming", "Входящий"
        OUTGOING = "outgoing", "Исходящий"
        INTERNAL = "internal", "Внутренний"

    class Status(models.TextChoices):
        DRAFT = "draft", "Черновик"
        REGISTERED = "registered", "Зарегистрирован"
        IN_PROGRESS = "in_progress", "На исполнении"
        CONTROL = "control", "На контроле"
        ARCHIVED = "archived", "В архиве"

    reg_number = models.CharField("Регистрационный номер", max_length=40, unique=True, blank=True)
    doc_date = models.DateField("Дата документа", default=timezone.localdate)
    kind = models.CharField("Тип", max_length=20, choices=Kind.choices, default=Kind.INCOMING)
    subject = models.CharField("Тема", max_length=250)
    author = models.CharField("Автор / отправитель", max_length=160, blank=True)
    status = models.CharField("Статус", max_length=20, choices=Status.choices, default=Status.DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.reg_number:
            year = timezone.localdate().year
            self.reg_number = f"DF-{year}-{timezone.now().strftime('%y%m%d%H%M%S%f')[-8:]}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reg_number} — {self.subject}"

class Task(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новое"
        IN_PROGRESS = "in_progress", "В работе"
        REVIEW = "review", "На проверке"
        DONE = "done", "Выполнено"

    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=250)
    assignee = models.CharField(max_length=160)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    result_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["due_date", "-created_at"]

    def __str__(self):
        return self.title
