from django.db import models
from django import forms


class Usluga(models.Model):
    nazwa = models.CharField(max_length=100)
    opis = models.TextField()
    cena = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.nazwa

class Zgloszenie(models.Model):

    usluga = models.ForeignKey(
        Usluga,
        on_delete=models.CASCADE,
        verbose_name="Usługa",
        null=True,
        blank=True,
    )

    imie_nazwisko = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    adres = models.CharField(max_length=200)
    opis = models.TextField()
    data_dodania = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.imie_nazwisko