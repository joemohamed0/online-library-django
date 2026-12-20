from django import forms

from .models import Book


class BookForm(forms.ModelForm):
    """Add / Edit book form. The rules come from the model fields, so Django
    adds the HTML attributes AND checks them again on the server.
    status, borrowed_by and borrow_date are not in the form on purpose."""

    class Meta:
        model = Book
        fields = ["title", "author", "category", "description"]
        widgets = {
            # Django adds required and maxlength by itself, we add the rest like Phase 2
            "title": forms.TextInput(attrs={"minlength": 2}),
            "author": forms.TextInput(attrs={
                "pattern": "[A-Za-z .\\-]+",
                "title": "Letters, spaces, dots and hyphens only (for example: Robert C. Martin).",
            }),
            "description": forms.Textarea(attrs={"minlength": 20}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].choices = [("", "-- Choose --")] + list(Book.Category.choices)


class SearchForm(forms.Form):
    """Catalogue search. Every field is optional and the filled ones combine."""

    title = forms.CharField(required=False, max_length=100,
                            widget=forms.TextInput(attrs={"type": "search", "placeholder": "Search by title"}))
    author = forms.CharField(required=False, max_length=100,
                             widget=forms.TextInput(attrs={"type": "search", "placeholder": "Search by author"}))
    category = forms.ChoiceField(required=False, choices=[("", "All")] + list(Book.Category.choices))
    status = forms.ChoiceField(required=False, label="Availability",
                               choices=[("", "All")] + list(Book.Status.choices))
