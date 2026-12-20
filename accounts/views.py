from django.contrib import messages
from django.contrib.auth import login, logout
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import LoginForm, SignUpForm
from .helpers import home_url_name
from .models import User


def signup_view(request):
    # A logged-in user doesn't need this page
    if request.user.is_authenticated:
        return redirect(home_url_name(request.user))

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()  # the password is hashed here
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("login")
    else:
        form = SignUpForm()
    return render(request, "accounts/signup.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect(home_url_name(request.user))

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if form.cleaned_data["remember"]:
                # Remember me: keep the session for 2 weeks
                request.session.set_expiry(60 * 60 * 24 * 14)
            return redirect(home_url_name(user))
    else:
        form = LoginForm(request)
    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


# ----- small JSON views used by signup.js while the user types -----
# They only answer yes or no: {"taken": true} or {"taken": false}

def check_username(request):
    username = request.GET.get("username", "").strip()
    taken = username != "" and User.objects.filter(username__iexact=username).exists()
    return JsonResponse({"taken": taken})


def check_email(request):
    email = request.GET.get("email", "").strip()
    taken = email != "" and User.objects.filter(email__iexact=email).exists()
    return JsonResponse({"taken": taken})
