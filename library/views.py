from datetime import date

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.helpers import role_required

from .forms import BookForm, SearchForm
from .helpers import filter_books
from .models import Book


# ---------- Page 1: Home (everyone) ----------

def home(request):
    # The last three books added, newest first
    recent_books = Book.objects.order_by("-id")[:3]
    return render(request, "library/home.html", {"recent_books": recent_books})


def cover(request):
    return render(request, "library/cover.html")


# ---------- Page 4: Catalogue and search (user only) ----------

@role_required("user")
def catalogue(request):
    form = SearchForm(request.GET)  # GET, so the result page has a URL you can bookmark
    books = Book.objects.all()
    if form.is_valid():
        books = filter_books(books, form.cleaned_data)
    searching = any(request.GET.get(name) for name in ["title", "author", "category", "status"])
    return render(request, "library/catalogue.html", {
        "form": form,
        "books": books,
        "searching": searching,
        "library_empty": not Book.objects.exists(),
    })


# ---------- Page 5: Book details (user only) ----------

@role_required("user")
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)  # unknown id -> 404 page
    return render(request, "library/book_detail.html", {"book": book})


@role_required("user")
@require_POST
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    # One conditional update: it only changes the row if the book is still Available.
    # If two users click at the same moment, only one of them gets 1 changed row.
    changed = Book.objects.filter(pk=pk, status=Book.Status.AVAILABLE).update(
        status=Book.Status.BORROWED,
        borrowed_by=request.user,
        borrow_date=date.today(),
    )
    if changed == 0:
        messages.error(request, "Sorry, this book has already been borrowed and is not available.")
    else:
        messages.success(request, f'You borrowed "{book.title}". It is now in My Borrowed Books.')
    return redirect("book_detail", pk=pk)


@role_required("user")
@require_POST
def return_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    # Only the user who borrowed the book can return it
    changed = Book.objects.filter(pk=pk, borrowed_by=request.user).update(
        status=Book.Status.AVAILABLE,
        borrowed_by=None,
        borrow_date=None,
    )
    if changed == 0:
        messages.error(request, "Only the user who borrowed this book can return it.")
    else:
        messages.success(request, f'You returned "{book.title}". Thank you!')
    # Go back to the page the button was on (details or My Borrowed Books)
    if request.POST.get("next") == "my_books":
        return redirect("my_books")
    return redirect("book_detail", pk=pk)


# ---------- Page 6: My Borrowed Books (user only) ----------

@role_required("user")
def my_books(request):
    books = Book.objects.filter(borrowed_by=request.user)
    return render(request, "library/my_books.html", {"books": books})


# ---------- Page 7: Admin book list (admin only) ----------

@role_required("admin")
def manage_books(request):
    books = Book.objects.select_related("borrowed_by")
    return render(request, "library/manage_books.html", {"books": books})


@role_required("admin")
@require_POST
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if not book.is_available():
        messages.error(
            request,
            f'"{book.title}" cannot be deleted because it is currently borrowed by '
            f"{book.borrowed_by}. It can be deleted after it is returned.",
        )
    else:
        book.delete()
        messages.success(request, f'The book "{book.title}" was deleted.')
    return redirect("manage_books")


# ---------- Page 8: Add / Edit book (admin only) ----------

@role_required("admin")
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()  # status is Available by default
            messages.success(request, "The book was added successfully.")
            return redirect("manage_books")
    else:
        form = BookForm()
    return render(request, "library/book_form.html", {"form": form, "editing": False})


@role_required("admin")
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        # instance=book: the same form, filled with this book
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()  # only title, author, category, description can change
            messages.success(request, "The book was updated successfully.")
            return redirect("manage_books")
    else:
        form = BookForm(instance=book)
    return render(request, "library/book_form.html", {"form": form, "editing": True, "book": book})
