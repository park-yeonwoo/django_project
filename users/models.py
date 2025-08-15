from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, null=True)  # 추가 필드 예시
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "-updated_at"]  # ORM 최적화 베스트 프랙티스
        indexes = [models.Index(fields=["username"])]

    def __str__(self):
        return self.username
