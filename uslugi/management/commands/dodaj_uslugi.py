from django.core.management.base import BaseCommand
from uslugi.models import Usluga


class Command(BaseCommand):
    help = "Dodaje przykładowe usługi do bazy danych"

    def handle(self, *args, **kwargs):

        uslugi = [
            {
                "nazwa": "Czyszczenie przewodów kominowych",
                "opis": "Usuwanie sadzy i zanieczyszczeń z przewodów kominowych.",
                "cena": 200.00,
            },
            {
                "nazwa": "Okresowy przegląd kominiarski",
                "opis": "Kontrola stanu technicznego przewodów kominowych i wentylacyjnych.",
                "cena": 150.00,
            },
            {
                "nazwa": "Odbiór kominiarski budynku",
                "opis": "Odbiór przewodów kominowych przed oddaniem budynku do użytkowania.",
                "cena": 300.00,
            },
            {
                "nazwa": "Kontrola przewodów wentylacyjnych",
                "opis": "Sprawdzenie drożności i poprawności działania wentylacji.",
                "cena": 180.00,
            },
            {
                "nazwa": "Opinia kominiarska",
                "opis": "Przygotowanie opinii technicznej dotyczącej stanu przewodów kominowych.",
                "cena": 250.00,
            },
        ]

        for usluga in uslugi:
            Usluga.objects.get_or_create(
                nazwa=usluga["nazwa"],
                defaults={
                    "opis": usluga["opis"],
                    "cena": usluga["cena"],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Przykładowe usługi zostały dodane.")
        )