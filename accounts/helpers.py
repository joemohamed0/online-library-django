# helpers.py - role checks shared by every app (replaces requireRole() from auth.js)
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def home_url_name(user):
    """Main page of each role (was getHomePage() in Phase 2)."""
    if user.role == "admin":
        return "manage_books"
    return "catalogue"


def role_required(role):
    """Use it like @role_required("admin").
    A guest is sent to login, a user with the wrong role gets the 403 page."""

    def decorator(view):
        @wraps(view)
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.role != role:
                return render(request, "access_denied.html", status=403)
            return view(request, *args, **kwargs)

        return wrapper

    return decorator
