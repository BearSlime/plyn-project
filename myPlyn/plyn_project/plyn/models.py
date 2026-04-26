from django.db import models

class Task(models.Model):
    PRIORITY_CHOICES = [
        ('HIGH', '높음'),
        ('MEDIUM', '중간'),
        ('LOW', '낮음'),
    ]

    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
