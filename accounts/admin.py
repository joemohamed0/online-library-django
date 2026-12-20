from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


# Registered only so the TA can inspect the users in the Django admin
@admin.register(User)
class LibraryUserAdmin(UserAdmin):
    list_display = ["id", "username", "email", "role", "is_staff"]
    list_filter = ["role", "is_staff"]
    fieldsets = UserAdmin.fieldsets + (("Library", {"fields": ["role"]}),)
