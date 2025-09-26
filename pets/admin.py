from django.contrib import admin
from .models import Animal

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'especie', 'raza', 'edad', 'estado_salud', 'fecha_registro']
    list_filter = ['especie', 'fecha_registro']
    search_fields = ['nombre', 'especie', 'raza', 'descripcion']
    date_hierarchy = 'fecha_registro'
