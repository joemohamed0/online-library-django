# helpers.py - search logic (was the filter function in catalogue.js)


def filter_books(books, data):
    """Start from all books and add one .filter() for every box the user filled in,
    so the filters combine. icontains = contains, ignoring capital letters."""
    if data.get("title"):
        books = books.filter(title__icontains=data["title"])
    if data.get("author"):
        books = books.filter(author__icontains=data["author"])
    if data.get("category"):
        books = books.filter(category=data["category"])
    if data.get("status"):
        books = books.filter(status=data["status"])
    return books
