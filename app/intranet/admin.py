from django.contrib import admin
from .models import CotizacionEvento

@admin.register(CotizacionEvento)
class CotizacionEventoAdmin(admin.ModelAdmin):
    list_display = ("id", "tipo_evento", "fecha", "invitados", "estado", "created_at")
    list_filter = ("estado", "fecha")
    search_fields = ("tipo_evento", "nombre_contacto", "email_contacto", "telefono_contacto", "comuna_ciudad")