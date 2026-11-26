
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect
from .models import Film
import random


# ANA SAYFA
def home(request):
    return redirect("/filmler/")


# FİLM LİSTESİ
def film_listesi(request):

    arama = request.GET.get("q", "").strip()
    secilen_tur = request.GET.get("tur", "").strip()

    # Filmleri veritabanından getir
    filmler = Film.objects.all().order_by("id")

    # Film adına göre arama
    if arama:
        filmler = filmler.filter(ad__icontains=arama)

    # Film türüne göre filtreleme
    if secilen_tur:
        filmler = filmler.filter(tur=secilen_tur)

    return render(
        request,
        "movies/film_listesi.html",
        {
            "filmler": filmler,
            "arama": arama,
            "secilen_tur": secilen_tur,
        }
    )


# FİLM DETAY SAYFASI
def film_detay(request, film_id):

    film = get_object_or_404(Film, id=film_id)

    return render(
        request,
        "movies/film_detay.html",
        {"film": film}
    )


# RASTGELE FİLM ÖNERİ SİSTEMİ
def film_oner(request):

    filmler = list(Film.objects.all())

    if not filmler:
        return HttpResponse(
            "Henüz veritabanında film bulunmuyor."
        )

    secilen_film = random.choice(filmler)

    return render(
        request,
        "movies/film_oner.html",
        {"film": secilen_film}
    )
