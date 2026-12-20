import re

from django.core.exceptions import ValidationError


class StrongPasswordValidator:
    """Password rule used at sign-up (listed in AUTH_PASSWORD_VALIDATORS):
    at least 8 characters with an uppercase letter, a lowercase letter and a digit."""

    def validate(self, password, user=None):
        if (len(password) < 8
                or not re.search(r"[A-Z]", password)
                or not re.search(r"[a-z]", password)
                or not re.search(r"[0-9]", password)):
            raise ValidationError(
                "The password must have at least 8 characters with an uppercase letter, "
                "a lowercase letter and a digit.",
                code="weak_password",
            )

    def get_help_text(self):
        return "At least 8 characters, with an uppercase letter, a lowercase letter and a digit."
