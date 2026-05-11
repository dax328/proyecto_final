from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegistroUsuarioForm(UserCreationForm):
    """
    Formulario personalizado para registrar usuarios.
    Permite elegir si la cuenta será de Estudiante o de Profesor.
    """
    ROL_CHOICES = (
        ('estudiante', 'Soy Estudiante'),
        ('profesor', 'Soy Profesor'),
    )
    
    rol = forms.ChoiceField(
        choices=ROL_CHOICES, 
        widget=forms.RadioSelect, 
        label="¿Cómo deseas usar la plataforma?"
    )
    email = forms.EmailField(required=True, label="Correo Electrónico")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def save(self, commit=True):
        # Guardamos el usuario base
        user = super().save(commit=False)
        
        # Verificamos qué rol eligió
        rol_elegido = self.cleaned_data.get('rol')
        if rol_elegido == 'profesor':
            # Si es profesor, le damos permisos de staff para que acceda a su panel
            user.is_staff = True
            
        if commit:
            user.save()
        return user