from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("filmler/", views.film_listesi, name="film_listesi"),
    path("filmler/<int:film_id>/", views.film_detay, name="film_detay"),
    path("oner/", views.film_oner, name="film_oner"),
]