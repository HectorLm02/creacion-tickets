from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings  # Para usar el modelo de usuario personalizado
from django.utils.timezone import now

# Modelo de Usuario personalizado
class Usuario(AbstractUser):
    ROLES = (
        ('cliente', 'Cliente'),
        ('administrador', 'Administrador'),
        ('tecnico', 'Técnico'),
    )
    rol = models.CharField(max_length=15, choices=ROLES, default='cliente')

    # Cambiar el related_name para evitar conflictos
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='usuario_set',  # Cambiado a usuario_set para evitar el conflicto
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='usuario_set',  # Cambiado a usuario_set para evitar el conflicto
        blank=True,
    )

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"

# Modelo de Ticket
class Ticket(models.Model):
    ESTADOS = (
        ('abierto', 'Abierto'),
        ('en_progreso', 'En Progreso'),
        ('cerrado', 'Cerrado'),
    )

    # Relación con el usuario que crea el ticket
    creador = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='tickets_creados',
        null=True,  # Permitir nulos en la base de datos
        blank=True
    )
    titulo = models.CharField(max_length=255)  # Título descriptivo del ticket
    descripcion = models.TextField()  # Detalle del problema
    imagen = models.ImageField(upload_to='tickets/', null=True, blank=True)  # Imagen opcional
    estado = models.CharField(max_length=20, choices=ESTADOS, default='abierto')  # Estado del ticket
    fecha_creacion = models.DateTimeField(default=now)  # Fecha y hora de creación

    def __str__(self):
        return f"Ticket #{self.id}: {self.titulo} ({self.get_estado_display()})"