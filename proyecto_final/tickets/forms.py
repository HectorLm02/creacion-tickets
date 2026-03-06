from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario
from .models import Ticket

class RegistroUsuarioForm(UserCreationForm):
    # Campos adicionales para el registro
    rol = forms.ChoiceField(choices=Usuario.ROLES, required=True)

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'password1', 'password2', 'rol']

class CrearTicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['titulo', 'descripcion', 'imagen']


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['titulo', 'descripcion', 'estado']

    def save(self, commit=True):
        ticket = super().save(commit=False)
        ticket.creador = self.user  
        if commit:
            ticket.save()
        return ticket
    
class TicketStatusForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['estado'] 
        widgets = {
            'estado': forms.Select(choices=Ticket.ESTADOS),  
        }