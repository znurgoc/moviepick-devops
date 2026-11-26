
from django.contrib import admin
from .models import Film


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ("ad", "tur", "yil", "imdb", "yonetmen")
    search_fields = ("ad", "yonetmen")
    list_filter = ("tur", "yil")

