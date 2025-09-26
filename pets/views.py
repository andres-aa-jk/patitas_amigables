from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Animal
from .forms import AnimalForm
import logging
logger = logging.getLogger(__name__)

def home(request):
    animales = Animal.objects.all().order_by('-fecha_registro')
    return render(request, 'pets/home.html', {'animales': animales})

def about(request):
    return render(request, 'pets/about.html')

def contact(request):
    return render(request, 'pets/contact.html')

@login_required
def add_animal(request):
    if request.method == 'POST':
        form = AnimalForm(request.POST, request.FILES)
        if form.is_valid():
            animal = form.save(commit=False)
            animal.registrado_por = request.user
            animal.save()
            messages.success(request, '¡Animal registrado exitosamente!')
            return redirect('home')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
            logger.warning('Add animal form errors: %s', form.errors.as_json())
    else:
        form = AnimalForm()
    return render(request, 'pets/add_animal.html', {'form': form})
