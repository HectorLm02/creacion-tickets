from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import RegistroUsuarioForm
from .forms import CrearTicketForm
from .models import Ticket
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import TicketForm
from django.http import HttpResponseBadRequest
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import TicketStatusForm
from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.


def registro_usuario(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            print(f"Usuario registrado: {usuario.username}")
            login(request, usuario)
            return redirect('login')
        else:
            print("Errores en el formulario:", form.errors)  
    else:
        form = RegistroUsuarioForm()

    return render(request, 'tickets/registro.html', {'form': form})


def crear_ticket(request):
    if request.method == "POST":
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        imagen = request.FILES.get('imagen')  # Verificar si hay imagen subida

        if not titulo or not descripcion:
            return HttpResponseBadRequest("Faltan datos requeridos")

        # Comprobar si el usuario está autenticado
        creador = request.user if request.user.is_authenticated else None

        # Crear el ticket
        ticket = Ticket(
            titulo=titulo,
            descripcion=descripcion,
            imagen=imagen,
        )
        ticket.save()

        return redirect("confirmacion_ticket")  # Cambia la ruta
    else:
        return render(request, "tickets/crear_ticket.html")
    


def confirmacion_ticket(request):
    
    return render(request, "tickets/confirmacion_ticket.html")





def es_tecnico(user):
    return user.groups.filter(name='Tecnicos').exists()  #tener un grupo 'Tecnicos'

@login_required
@user_passes_test(es_tecnico)  #solo los técnicos puedan acceder
def actualizar_estado_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        form = TicketStatusForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()  # Guarda solo el estado actualizado
            return redirect('login', ticket_id=ticket.id)
    else:
        form = TicketStatusForm(instance=ticket)

    return render(request, 'tickets/actualizar_estado.html', {'form': form, 'ticket': ticket})