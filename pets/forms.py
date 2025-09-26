from django import forms
from .models import Animal

class AnimalForm(forms.ModelForm):
    # Explicitly declare decimal fields to control decimal_places and avoid old model-level validators
    latitud = forms.DecimalField(max_digits=100, decimal_places=16, widget=forms.HiddenInput(), required=True)
    longitud = forms.DecimalField(max_digits=100, decimal_places=16, widget=forms.HiddenInput(), required=True)

    class Meta:
        model = Animal
        fields = ['nombre', 'especie', 'raza', 'edad', 'estado_salud', 
                 'descripcion', 'foto', 'latitud', 'longitud']
        labels = {
            'nombre': 'Nombre (si se conoce)',
            'especie': 'Especie',
            'raza': 'Raza (si se conoce)',
            'edad': 'Edad aproximada',
            'estado_salud': 'Estado de salud',
            'descripcion': 'Descripción',
            'foto': 'Fotografía',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Default especie to 'perro' and estado_salud to 'saludable' for convenience
        if not self.initial.get('especie') and not self.data.get('especie'):
            self.initial['especie'] = 'perro'
        if not self.initial.get('estado_salud') and not self.data.get('estado_salud'):
            self.initial['estado_salud'] = 'saludable'
        widgets = {
            'latitud': forms.HiddenInput(),
            'longitud': forms.HiddenInput(),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'estado_salud': forms.Select(attrs={'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'especie': forms.Select(attrs={'class': 'form-control'}),
            'raza': forms.TextInput(attrs={'class': 'form-control'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control'}),
            'foto': forms.ClearableFileInput(attrs={'class': 'form-control', 'accept': '*/*'}),
        }
        
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad and edad < 0:
            raise forms.ValidationError('La edad no puede ser negativa')
        return edad