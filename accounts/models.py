from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """사용자 모델"""
    # 부모(AbstractUser)의 email 필드를 사용하지 않음
    email = None
    first_name =None
    last_name =None

    name = models.CharField(max_length=10)
    age = models.IntegerField(null=True, blank=True)
    GENDER_CHOICES = (
        ("M", "남성"),
        ("F", "여성"),
        ("U", "기타/미상"),
    )
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    trust_score = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username
