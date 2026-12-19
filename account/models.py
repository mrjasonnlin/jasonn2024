from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    fullName = models.CharField(max_length=128)
    website = models.URLField(blank=True, null=True)
    address = models.CharField(max_length=128, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='相片')
    avatar_url = models.CharField(max_length=512, blank=True, verbose_name='相片網址')
    bio = models.TextField(blank=True, null=True, verbose_name='自我介紹')

    def __str__(self):
        return self.fullName + ' (' + self.username + ')'
