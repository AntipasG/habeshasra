from django.db import models
from django.conf import settings

JOB_LEVELS = [
    ("entry", "Entry"),
    ("standard", "Standard"),
    ("premium", "Premium"),
]

class Job(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    budget = models.IntegerField()

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    level = models.CharField(
        max_length=20,
        choices=JOB_LEVELS,
        default="standard"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title