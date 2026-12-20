from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Our user table. It has everything Django's user has
    (username, email, password hash...) plus a role."""

    class Role(models.TextChoices):
        USER = "user", "User"
        ADMIN = "admin", "Administrator"

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)

    def is_library_admin(self):
        return self.role == self.Role.ADMIN

    def __str__(self):
        return self.username
