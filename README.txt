ONLINE LIBRARY - IS231 Web Technology - Project Phase 3
Project 2 | Group 33 | TA: Nourhan Hussein
=====================================================================

1. HOW TO RUN THE PROJECT (from a clean copy)
---------------------------------------------------------------------
Needs Python 3.10 or newer.

   python -m venv venv
   venv\Scripts\activate            (Windows)
   source venv/bin/activate         (Mac / Linux)
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver

Then open http://127.0.0.1:8000/
The project cover page is at http://127.0.0.1:8000/cover/
The Django admin (for inspecting the tables) is at http://127.0.0.1:8000/django-admin/

Django version: 5.2 (the current LTS release). No third-party Django packages,
no CSS or JavaScript frameworks.


2. DEMO LOGINS (already in db.sqlite3)
---------------------------------------------------------------------
   Role                    Username      Password
   Superuser (Django admin) superadmin   Admin1234
   Administrator            librarian    Admin1234
   User                     ahmed_ali    User1234   (has borrowed 2 books)
   User                     sara99       User1234   (has borrowed 1 book)

The superuser is only for the Django admin at /django-admin/. Inside the website
it is a normal user. Pages 7 and 8 are the real administrator pages.
The demo books and users were entered through the website itself.


3. MODELS
---------------------------------------------------------------------
accounts.User  (extends Django's AbstractUser, set as AUTH_USER_MODEL)
   - id            system-generated primary key
   - username      from AbstractUser (sign-up limits it to 20 characters)
   - email         from AbstractUser (unique, checked ignoring case)
   - password      stored as a hash by Django, never as plain text
   - role          "user" or "admin" (TextChoices), default "user"

library.Book  (one row = one borrowable copy; two copies = two rows)
   - id            system-generated primary key
   - title         CharField, max 100, at least 2 characters
   - author        CharField, max 100, letters, spaces, dots and hyphens only
   - category      choices: Fiction, History, Science, Technology, Biography, Philosophy
   - description   TextField, 20 to 500 characters
   - status        choices: Available or Borrowed, default Available (set by the views only)
   - borrowed_by   ForeignKey to User, empty when the book is available (set by the views only)
   - borrow_date   DateField, empty when the book is available (set by the views only)

Relationships and on_delete:
   - Book.borrowed_by -> User, on_delete=PROTECT.
     A user who still holds a book can't be deleted. CASCADE would delete the
     library's book, and SET_NULL would leave a "Borrowed" book with no borrower.
     The user returns the book first, then the account can be deleted.

Phase 2 -> Phase 3: the users and books tables in localStorage became these two
models. The stored user id in "borrowedBy" became the borrowed_by foreign key.
storage.js, auth.js, nav.js and library.js were retired.


4. URLS
---------------------------------------------------------------------
   URL                               Name            Who          Page
   /                                 home            everyone     1. Home
   /accounts/signup/                 signup          guests       2. Sign-up
   /accounts/login/                  login           guests       3. Login
   /accounts/logout/                 logout          logged in    logout (POST only)
   /accounts/check-username/         check_username  everyone     JSON {"taken": true/false}
   /accounts/check-email/            check_email     everyone     JSON {"taken": true/false}
   /books/                           catalogue       user         4. Catalogue and search
   /books/<id>/                      book_detail     user         5. Book details
   /books/<id>/borrow/               borrow_book     user         borrow (POST only)
   /books/<id>/return/               return_book     user         return (POST only)
   /my-books/                        my_books        user         6. My Borrowed Books
   /manage/books/                    manage_books    admin        7. Admin book list
   /manage/books/new/                add_book        admin        8. Add book
   /manage/books/<id>/edit/          edit_book       admin        8. Edit book
   /manage/books/<id>/delete/        delete_book     admin        delete (POST only)
   /cover/                           cover           everyone     project cover page
   /django-admin/                    -               superuser    Django admin

A guest who opens a user or admin page is sent to the login page.
A logged-in user with the wrong role gets the "Access Denied" page (403).
A logged-in user who opens login or sign-up is sent to their own main page.
An unknown id in the URL gives a 404 page.


5. VALIDATION RULES
---------------------------------------------------------------------
Every form is checked twice: in the browser (client side, kept from Phase 2)
and again by Django (server side). The server's answer is final.

5.1 Sign-up form  (accounts/forms.py -> SignUpForm, a UserCreationForm)
   Rule                                   Client side                    Server side (where)
   Username required, 3-20 characters     HTML5 required, minlength,     form field max_length=20 + MinLengthValidator(3)
                                          maxlength
   Username letters/digits/_ only         HTML5 pattern + title          RegexValidator on the form field
   Username not taken (ignoring case)     signup.js asks                 clean_username() with username__iexact
                                          /accounts/check-username/
   Email required and valid               HTML5 required, type=email     EmailField(required=True)
   Email not taken (ignoring case)        signup.js asks                 clean_email() with email__iexact
                                          /accounts/check-email/
   Role is User or Administrator          HTML5 required select          ChoiceField with User.Role choices
                                                                         (any other value is rejected)
   Password strength (8+, upper,          HTML5 minlength, pattern,      StrongPasswordValidator in
   lower, digit)                          title                          accounts/validators.py, listed in
                                                                         AUTH_PASSWORD_VALIDATORS
   Confirm password matches               signup.js (setCustomValidity)  UserCreationForm checks password1 == password2
   Agree to the rules                     HTML5 required checkbox        BooleanField(required=True)
   No field made only of spaces           -                              Django's CharField strips spaces, so
                                                                         spaces only = "This field is required"
   Self-registered users never get is_staff or is_superuser (they are not form fields).

5.2 Login form  (accounts/forms.py -> LoginForm, an AuthenticationForm)
   Both fields required                   HTML5 required                 AuthenticationForm
   Correct username and password          -                              AuthenticationForm, one generic message:
                                                                         "Invalid username or password"
   Remember me (optional bonus)           checkbox                       request.session.set_expiry(2 weeks)

5.3 Add / Edit book form  (library/forms.py -> BookForm, a ModelForm)
   Title required, 2-100 characters       HTML5 required, minlength,     Book.title max_length=100 + MinLengthValidator(2)
                                          maxlength
   Author required, letters, spaces,      HTML5 required, pattern,       Book.author RegexValidator
   dots and hyphens only                  title
   Category is one of the list            HTML5 required select          Book.category choices
   Description required, 20-500 chars     HTML5 required, minlength,     Book.description max_length=500 +
                                          maxlength                      MinLengthValidator(20)
   No field made only of spaces           book-form.js watchNotBlank()   Django's CharField strips spaces
   status, borrowed_by, borrow_date are not in the form, so a tampered POST that
   includes them has no effect. A new book is always saved as Available.

5.4 Search form  (library/forms.py -> SearchForm)
   All fields optional (required=False). Category and Availability must be one
   of their choices. The search logic is in library/helpers.py -> filter_books().

5.5 Action buttons (borrow, return, delete)
   All are POST forms with {% csrf_token %}. Each view checks the role, that the
   id exists (404 if not) and that the book is in the right state:
   - Borrow: one conditional update
     Book.objects.filter(pk=pk, status="Available").update(...).
     If 0 rows changed, someone else got there first -> "already borrowed" message.
   - Return: Book.objects.filter(pk=pk, borrowed_by=request.user).update(...).
     Only the borrower can return the book.
   - Delete: a borrowed book can't be deleted, the view refuses with a message.


6. ASSUMPTIONS
---------------------------------------------------------------------
- Every book row is one copy. Two copies of the same title are two rows.
- The catalogue also has an "Availability" filter (kept from Phase 2). All four
  filters combine.
- The home page shows the three most recently added books to everyone.
- Administrators manage books but do not borrow them. Users borrow and return
  but can't add, edit or delete.
- An admin's edit form never changes the status or the borrower.
- A borrowed book can't be deleted: the Delete button for a borrowed book has no
  dialog, the server refuses and shows a message that says why. An available book
  opens a confirmation dialog that names the book.
- The session ends when the browser closes (SESSION_EXPIRE_AT_BROWSER_CLOSE = True),
  unless "Remember me" is ticked (2 weeks).
- The username and email availability checks only answer true or false.
- The superuser is for the Django admin only.
- Dates use the Africa/Cairo time zone.
- DEBUG = True is fine for the course, it would not be used on a real server.
