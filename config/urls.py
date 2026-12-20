from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("django-admin/", admin.site.urls),  # for the TA to inspect the tables
    path("accounts/", include("accounts.urls")),
    path("", include("library.urls")),
]
