from django.urls import path
from public.views import (
    home,
    cotizar_evento,
    cotizar_evento_paso,
    cotizar_evento_resumen,
    cotizar_evento_ok,
)

urlpatterns = [
    path("", home, name="home"),
    path("cotizar-evento/", cotizar_evento, name="cotizar_evento"),
    path("cotizar-evento/paso/<int:paso>/", cotizar_evento_paso, name="cotizar_evento_paso"),
    path("cotizar-evento/resumen/", cotizar_evento_resumen, name="cotizar_evento_resumen"),
    path("cotizar-evento/ok/<int:cot_id>/", cotizar_evento_ok, name="cotizar_evento_ok"),
]