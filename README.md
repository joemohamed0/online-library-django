# Online Library

A library website built with **Django** for the IS231 Web Technology course at the Faculty of Computing and Artificial Intelligence, Cairo University (2026/2027).

Users can search the catalogue and borrow or return books. Administrators add, edit and delete books. All data is stored in a SQLite database, and every form is validated in the browser and again on the server.

## Features

- Sign-up and login with two roles: **User** and **Administrator** (custom Django user model)
- Role-based access control: guests are sent to login, a wrong role gets a 403 page
- Book catalogue with combined search filters (title, author, category, availability)
- Borrow and return books, with a safe conditional update so two users can't borrow the same copy
- Admin pages to add, edit and delete books, with a delete confirmation dialog
- Client-side validation (HTML5 + JavaScript) and server-side validation (Django forms, validators, `clean()` hooks)
- Live "username taken" check with `fetch()` and a small JSON endpoint

## Tech stack

Python · Django 5.2 · SQLite · HTML · CSS · JavaScript (no frameworks)

## Run it locally

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac / Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

Demo accounts are included in `db.sqlite3` (see `README.txt` for the logins).

## Project structure

```
config/      settings and main URLs
accounts/    user model, sign-up, login, logout, role checks
library/     book model, forms, views, search helper
templates/   base layout, navbar and one template per page
static/      CSS and JavaScript
```

## Team

Built by Group 33:
Youssef Mohamed Ameen, Abdelazeez Makki, Omer Nasraldin, Chan Bagat and Amr Mohamed.
