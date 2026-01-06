from django import forms
from .models import LoteCultivo, ProcesoTransformacion, LogisticaEnvio

class LoteForm(forms.ModelForm):
    class Meta:
        model = LoteCultivo
        exclude = ['codigo_trazabilidad'] # El servicio lo genera
        widgets = {'fecha_cosecha': forms.DateInput(attrs={'type': 'date'})}

class ProcesoForm(forms.ModelForm):
    class Meta:
        model = ProcesoTransformacion
        exclude = ['lote', 'fecha_proceso']
    
class EnvioForm(forms.ModelForm):
    class Meta:
        model = LogisticaEnvio
        exclude = ['lote']
        widgets = {'fecha_salida': forms.DateInput(attrs={'type': 'date'})}