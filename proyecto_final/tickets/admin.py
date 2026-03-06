from django.contrib import admin
from .models import Ticket, Usuario

# Register your models here.
admin.site.register(Usuario)

admin.site.register(Ticket)