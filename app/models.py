from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager


class CustomUserManager(BaseUserManager):

    def create_user(self, account_number, password=None, **extra_fields):
        user = self.model(account_number=account_number, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, account_number, password):
        user = self.create_user(account_number, password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        return user


class CustomUser(AbstractUser):
    username = None

    account_number = models.CharField(max_length=20, unique=True)
    balance = models.PositiveIntegerField()
    phone = models.CharField(max_length=13)

    USERNAME_FIELD = "account_number"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.account_number