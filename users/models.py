from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pen_name = models.CharField(max_length=100, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    
    def __str__(self):
        return self.username