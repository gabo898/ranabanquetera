from django.db import models

class CotizacionEvento(models.Model):
    class Estado(models.TextChoices):
        NUEVA = "NUEVA", "Nueva"
        EN_REVISION = "EN_REVISION", "En revisión"
        COTIZADA = "COTIZADA", "Cotizada"
        CERRADA = "CERRADA", "Cerrada"
        CANCELADA = "CANCELADA", "Cancelada"

    # Paso 1
    categoria_evento = models.CharField(max_length=40)  # social/corporativo/etc (texto simple)
    tipo_evento = models.CharField(max_length=80)       # matrimonio, cumpleaños, etc
    fecha = models.DateField()
    hora_inicio = models.TimeField(null=True, blank=True)
    invitados = models.PositiveIntegerField()

    region = models.CharField(max_length=80, blank=True, default="")
    comuna_ciudad = models.CharField(max_length=80, blank=True, default="")
    direccion = models.CharField(max_length=160, blank=True, default="")

    # Paso 2 (servicios)
    # Guardamos un JSON con selección + detalles (ej: variedades, notas)
    servicios = models.JSONField(default=dict, blank=True)

    # Paso 3 (extras)
    extras = models.JSONField(default=dict, blank=True)

    # Paso 4 (contacto)
    nombre_contacto = models.CharField(max_length=120)
    email_contacto = models.EmailField()
    telefono_contacto = models.CharField(max_length=40)
    empresa = models.CharField(max_length=120, blank=True, default="")
    comentarios = models.TextField(blank=True, default="")

    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.NUEVA)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cotización #{self.id} - {self.tipo_evento} ({self.fecha})"