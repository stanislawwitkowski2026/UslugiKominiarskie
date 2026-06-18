from django.contrib import admin
#admin
#Sw284438

# Register your models here.
from django.contrib import admin
from .models import Usluga, Zgloszenie

admin.site.register(Usluga)
admin.site.register(Zgloszenie)