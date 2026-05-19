from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from profiles.models import Profile

class User(AbstractUser):
    is_freelancer = models.BooleanField(default=True)
    is_client = models.BooleanField(default=False)

    sra_connects = models.IntegerField(default=10)

    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
