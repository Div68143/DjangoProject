from django.db import models
from django.conf import settings


class Task(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    notes = models.TextField(blank=True, max_length=2000)
    due = models.DateField(blank=True, null=True)
    done = models.BooleanField(default=False)
