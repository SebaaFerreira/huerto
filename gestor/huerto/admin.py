from django.contrib import admin
from .models import *

@admin.register(Sector)
class SectorAdmin(admin.ModelAdmin):
    list_display= ('id', 'nombre')
    



@admin.register(Cultivo)
class SectorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'fecha_siembra', 'estado', 'sector')
    