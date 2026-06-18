from django.urls import path
from . import views

urlpatterns = [
    path("", views.strona_glowna, name="strona_glowna"),
    path("o-nas/", views.o_nas, name="o_nas"),
    path("uslugi/", views.lista_uslug, name="lista_uslug"),
    path("kontakt/", views.kontakt, name="kontakt"),
    path("zglos-wizyte/", views.zglos_wizyte, name="zglos_wizyte"),
]