from django.urls import path
from . import views

app_name = 'pets'

urlpatterns = [
    path('add_animal/', views.add_animal, name='add_animal'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]