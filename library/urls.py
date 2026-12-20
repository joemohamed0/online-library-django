from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cover/", views.cover, name="cover"),

    # user pages
    path("books/", views.catalogue, name="catalogue"),
    path("books/<int:pk>/", views.book_detail, name="book_detail"),
    path("books/<int:pk>/borrow/", views.borrow_book, name="borrow_book"),
    path("books/<int:pk>/return/", views.return_book, name="return_book"),
    path("my-books/", views.my_books, name="my_books"),

    # admin pages
    path("manage/books/", views.manage_books, name="manage_books"),
    path("manage/books/new/", views.add_book, name="add_book"),
    path("manage/books/<int:pk>/edit/", views.edit_book, name="edit_book"),
    path("manage/books/<int:pk>/delete/", views.delete_book, name="delete_book"),
]
