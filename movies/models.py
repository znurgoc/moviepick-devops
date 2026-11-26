from django.db import models


class Film(models.Model):
    ad = models.CharField(max_length=200)
    tur = models.CharField(max_length=100)
    yil = models.IntegerField()
    afis = models.CharField(max_length=200)
    imdb = models.FloatField()
    yonetmen = models.CharField(max_length=200)
    konu = models.TextField()

    def __str__(self):
        return self.ad
