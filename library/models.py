from django.conf import settings
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models


class Book(models.Model):
    """One borrowable copy of a book (two copies of the same title = two rows).
    The id is the system-generated primary key Django adds by itself."""

    class Category(models.TextChoices):
        FICTION = "Fiction"
        HISTORY = "History"
        SCIENCE = "Science"
        TECHNOLOGY = "Technology"
        BIOGRAPHY = "Biography"
        PHILOSOPHY = "Philosophy"

    class Status(models.TextChoices):
        AVAILABLE = "Available"
        BORROWED = "Borrowed"

    title = models.CharField(max_length=100, validators=[MinLengthValidator(2)])
    author = models.CharField(
        max_length=100,
        validators=[RegexValidator(
            r"^[A-Za-z .\-]+$",
            "Letters, spaces, dots and hyphens only (for example: Robert C. Martin).",
        )],
    )
    category = models.CharField(max_length=20, choices=Category.choices)
    description = models.TextField(max_length=500, validators=[MinLengthValidator(20)])

    # These three are never typed by the user, the views set them
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.AVAILABLE)
    # PROTECT: a user who still holds a book can't be deleted (see README)
    borrowed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="borrowed_books",
    )
    borrow_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["id"]

    def is_available(self):
        return self.status == self.Status.AVAILABLE

    def __str__(self):
        return f"{self.title} by {self.author}"
