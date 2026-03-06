from django.shortcuts import render, redirect
from django.urls import reverse

from .forms import Paso1EventoForm, Paso2ServiciosForm, Paso3ExtrasForm, Paso4ContactoForm
from intranet.models import CotizacionEvento

SESSION_KEY = "cotizacion_evento"

def _get_data(request):
    return request.session.get(SESSION_KEY, {})

def _set_data(request, data: dict):
    request.session[SESSION_KEY] = data
    request.session.modified = True

def _clear_data(request):
    if SESSION_KEY in request.session:
        del request.session[SESSION_KEY]
        request.session.modified = True

def home(request):
    return render(request, "public/home.html")

def cotizar_evento(request):
    # Entrada al wizard
    _clear_data(request)
    return redirect("cotizar_evento_paso", paso=1)

def cotizar_evento_paso(request, paso: int):
    data = _get_data(request)

    pasos = {
        1: (Paso1EventoForm, "public/cotizacion_evento/paso1.html"),
        2: (Paso2ServiciosForm, "public/cotizacion_evento/paso2.html"),
        3: (Paso3ExtrasForm, "public/cotizacion_evento/paso3.html"),
        4: (Paso4ContactoForm, "public/cotizacion_evento/paso4.html"),
    }
    if paso not in pasos:
        return redirect("cotizar_evento_resumen")

    FormClass, template = pasos[paso]

    if request.method == "POST":
        form = FormClass(request.POST)
        if form.is_valid():
            data[str(paso)] = form.cleaned_data
            _set_data(request, data)
            if paso < 4:
                return redirect("cotizar_evento_paso", paso=paso + 1)
            return redirect("cotizar_evento_resumen")
    else:
        initial = data.get(str(paso), {})
        form = FormClass(initial=initial)

    return render(request, template, {"form": form, "paso": paso})

def cotizar_evento_resumen(request):
    data = _get_data(request)
    if not data.get("1") or not data.get("4"):
        return redirect("cotizar_evento_paso", paso=1)

    if request.method == "POST":
        p1 = data.get("1", {})
        p2 = data.get("2", {})
        p3 = data.get("3", {})
        p4 = data.get("4", {})

        cot = CotizacionEvento.objects.create(
            categoria_evento=p1.get("categoria_evento", ""),
            tipo_evento=p1.get("tipo_evento", ""),
            fecha=p1.get("fecha"),
            hora_inicio=p1.get("hora_inicio"),
            invitados=p1.get("invitados", 0),
            region=p1.get("region", ""),
            comuna_ciudad=p1.get("comuna_ciudad", ""),
            direccion=p1.get("direccion", ""),
            servicios={
                "pizzas": bool(p2.get("pizzas")),
                "smash": bool(p2.get("smash")),
                "coctel": bool(p2.get("coctel")),
                "bar": bool(p2.get("bar")),
                "notas": p2.get("notas_servicios", ""),
            },
            extras={
                "arriendo_mobiliario": bool(p3.get("arriendo_mobiliario")),
                "personal_apoyo": bool(p3.get("personal_apoyo")),
                "traslado_fuera_zona": bool(p3.get("traslado_fuera_zona")),
                "notas": p3.get("notas_extras", ""),
            },
            nombre_contacto=p4.get("nombre_contacto", ""),
            email_contacto=p4.get("email_contacto", ""),
            telefono_contacto=p4.get("telefono_contacto", ""),
            empresa=p4.get("empresa", ""),
            comentarios=p4.get("comentarios", ""),
        )

        _clear_data(request)
        return redirect("cotizar_evento_ok", cot_id=cot.id)

    return render(request, "public/cotizacion_evento/resumen.html", {"data": data})

def cotizar_evento_ok(request, cot_id: int):
    return render(request, "public/cotizacion_evento/ok.html", {"cot_id": cot_id})