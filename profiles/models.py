from django.db import models
from django.conf import settings

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, blank=True)
    profession = models.CharField(max_length=120, blank=True)
    portfolio_link = models.URLField(blank=True)
    experience_years = models.IntegerField(default=0)
    education = models.TextField(blank=True)
    work_history = models.TextField(blank=True)

    is_public = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username