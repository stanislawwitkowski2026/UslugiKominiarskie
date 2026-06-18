from django.shortcuts import render
from .models import Usluga
from .forms import ZgloszenieForm

# Create your views here.
def strona_glowna(request):
    uslugi = Usluga.objects.all()

    return render(
        request,
        "uslugi/index.html",
        {"uslugi": uslugi}
    )


def o_nas(request):
    return render(request, "uslugi/o_nas.html")

def lista_uslug(request):
    uslugi = Usluga.objects.all()
    return render(
        request,
        "uslugi/lista_uslug.html",
        {"uslugi": uslugi}
    )

def kontakt(request):
    return render(request, "uslugi/kontakt.html")

def zglos_wizyte(request):
    if request.method == "POST":
        form = ZgloszenieForm(request.POST)

        if form.is_valid():
            form.save()

            form = ZgloszenieForm()

    else:
        form = ZgloszenieForm()

    return render(
        request,
        "uslugi/zglos_wizyte.html",
        {"form": form}
    )