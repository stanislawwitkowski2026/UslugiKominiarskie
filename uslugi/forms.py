from django import forms
from django.core.exceptions import ValidationError
import re

from .models import Zgloszenie


class ZgloszenieForm(forms.ModelForm):

    class Meta:
        model = Zgloszenie

        fields = [
            "usluga",
            "imie_nazwisko",
            "telefon",
            "adres",
            "opis",
        ]

        labels = {
            "usluga": "Wybierz usługę",
            "imie_nazwisko": "Imię i nazwisko",
            "telefon": "Numer telefonu",
            "adres": "Adres wykonania usługi",
            "opis": "Dodatkowe informacje",
        }

    def clean_telefon(self):
        telefon = self.cleaned_data["telefon"]

        telefon = telefon.replace(" ", "")

        if not re.fullmatch(r"(\+48)?\d{9}", telefon):
            raise ValidationError(
                "Podaj poprawny numer telefonu (9 cyfr)."
            )

        return telefon

    def clean_imie_nazwisko(self):
        imie = self.cleaned_data["imie_nazwisko"]

        if not re.fullmatch(
                r"[A-Za-zĄąĆćĘęŁłŃńÓóŚśŹźŻż\s\-]+",
                imie,
        ):
            raise ValidationError(
                "Imię i nazwisko może zawierać tylko litery."
            )

        return imie

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control"
            })