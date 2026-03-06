from django.urls import path
from django.contrib.auth.views import LoginView
from django.contrib.auth import views as auth_views
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('registro/', views.registro_usuario, name='registro'),
    path('crear_ticket/', views.crear_ticket, name='crear_ticket'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('confirmacion_ticket/', views.confirmacion_ticket, name='confirmacion_ticket'),
    path('<int:ticket_id>/actualizar_estado/', views.actualizar_estado_ticket, name='actualizar_estado_ticket'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

   