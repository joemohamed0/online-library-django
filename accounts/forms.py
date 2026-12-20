from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.validators import MinLengthValidator, RegexValidator

from .models import User


class SignUpForm(UserCreationForm):
    """Sign-up form. UserCreationForm already gives us password1 and password2,
    checks that they match, runs AUTH_PASSWORD_VALIDATORS and hashes the password."""

    username = forms.CharField(
        max_length=20,
        validators=[
            MinLengthValidator(3),
            RegexValidator(r"^[A-Za-z0-9_]+$", "Use letters, digits and underscores only (no spaces)."),
        ],
        # pattern and title are added by hand, Django adds required and maxlength by itself
        widget=forms.TextInput(attrs={
            "minlength": 3,
            "pattern": "[A-Za-z0-9_]+",
            "title": "3 to 20 characters: letters, digits and underscores only (no spaces).",
        }),
    )
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(label="Account Type", choices=User.Role.choices)
    agree = forms.BooleanField(required=True, label="I agree to the library rules")

    class Meta:
        model = User
        fields = ["username", "email", "role"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add the "-- Choose --" option, like Phase 2
        self.fields["role"].choices = [("", "-- Choose --")] + list(User.Role.choices)
        self.fields["password1"].widget.attrs.update({
            "minlength": 8,
            "pattern": "(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9]).{8,}",
            "title": "At least 8 characters with an uppercase letter, a lowercase letter and a digit.",
        })
        self.fields["password1"].help_text = ""
        self.fields["password2"].label = "Confirm Password"
        self.fields["password2"].help_text = ""

    def clean_username(self):
        username = self.cleaned_data["username"]
        # iexact = same name with different capital letters counts as taken
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("This username is already taken.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class LoginForm(AuthenticationForm):
    """AuthenticationForm checks the username and password for us."""

    remember = forms.BooleanField(required=False, label="Remember me")

    error_messages = {
        # One generic message: it never says which of the two was wrong
        "invalid_login": "Invalid username or password",
        "inactive": "Invalid username or password",
    }
