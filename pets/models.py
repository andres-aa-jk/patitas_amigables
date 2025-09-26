from django.db import models
from django.conf import settings

class Animal(models.Model):
    nombre = models.CharField(max_length=100, blank=True, null=True, verbose_name='Nombre')

    ESPECIE_CHOICES = [
        ('perro', 'Perro'),
        ('gato', 'Gato'),
        ('conejo', 'Conejo'),
        ('ave', 'Ave')
    ]
    especie = models.CharField(max_length=20, choices=ESPECIE_CHOICES, verbose_name='Especie')

    raza = models.CharField(max_length=50, blank=True, null=True, verbose_name='Raza')
    edad = models.IntegerField(blank=True, null=True, verbose_name='Edad')

    ESTADO_SALUD_CHOICES = [
        ('saludable', 'Saludable'),
        ('lesionado', 'Lesionado'),
        ('enfermo', 'Enfermo'),
        ('desnutrido', 'Desnutrido')
    ]
    estado_salud = models.CharField(max_length=20, choices=ESTADO_SALUD_CHOICES, verbose_name='Estado de salud')

    descripcion = models.TextField(verbose_name='Descripción')
    # Accept any uploaded file type for the photo field. We will fallback to a placeholder if the file
    # cannot be shown as an image in the frontend.
    foto = models.FileField(upload_to='animales/', verbose_name='Foto', blank=True, null=True)
    # Increase decimal precision to allow many decimal places coming from client-side floats.
    latitud = models.DecimalField(max_digits=100, decimal_places=16, verbose_name='Latitud')
    longitud = models.DecimalField(max_digits=100, decimal_places=16, verbose_name='Longitud')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de registro')
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='Registrado por')

    def __str__(self):
        return f"{self.especie} - {self.nombre if self.nombre else 'Sin nombre'}"

    class Meta:
        verbose_name = 'Animal'
        verbose_name_plural = 'Animales'
        ordering = ['-fecha_registro']
