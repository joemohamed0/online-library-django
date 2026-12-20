from django.contrib import admin

from .models import Book


# Registered only so the TA can inspect the data. Pages 7 and 8 are the real admin pages.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "author", "category", "status", "borrowed_by", "borrow_date"]
    list_filter = ["category", "status"]
    search_fields = ["title", "author"]
