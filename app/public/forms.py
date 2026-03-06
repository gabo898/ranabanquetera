from django import forms

CATEGORIAS = [
    ("social", "Social"),
    ("corporativo", "Corporativo"),
    ("cultural_publico", "Cultural / Público"),
    ("academico", "Académico"),
    ("infantil", "Infantil"),
    ("gastronomico", "Gastronómico"),
    ("otro", "Otro"),
]

class Paso1EventoForm(forms.Form):
    categoria_evento = forms.ChoiceField(choices=CATEGORIAS)
    tipo_evento = forms.CharField(max_length=80, help_text="Ej: matrimonio, cumpleaños, fin de año empresa...")
    fecha = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    hora_inicio = forms.TimeField(required=False, widget=forms.TimeInput(attrs={"type": "time"}))
    invitados = forms.IntegerField(min_value=1)

    region = forms.CharField(max_length=80, required=False)
    comuna_ciudad = forms.CharField(max_length=80, required=False)
    direccion = forms.CharField(max_length=160, required=False)

class Paso2ServiciosForm(forms.Form):
    # servicios base
    pizzas = forms.BooleanField(required=False)
    smash = forms.BooleanField(required=False)
    coctel = forms.BooleanField(required=False)
    bar = forms.BooleanField(required=False)

    # detalles opcionales
    notas_servicios = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Ej: pizza 5 variedades; bar 5 tragos; opción veggie; etc."
    )

class Paso3ExtrasForm(forms.Form):
    arriendo_mobiliario = forms.BooleanField(required=False, label="Arriendo mobiliario (mesas/sillas/vajilla/copería)")
    personal_apoyo = forms.BooleanField(required=False, label="Personal de apoyo adicional")
    traslado_fuera_zona = forms.BooleanField(required=False, label="Evento fuera de zona (considerar traslado)")
    notas_extras = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Detalla lo que necesitas arrendar o cualquier requerimiento logístico."
    )

class Paso4ContactoForm(forms.Form):
    nombre_contacto = forms.CharField(max_length=120)
    email_contacto = forms.EmailField()
    telefono_contacto = forms.CharField(max_length=40)
    empresa = forms.CharField(max_length=120, required=False)
    comentarios = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 4}))