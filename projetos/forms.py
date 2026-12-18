from django import forms
from django.forms import inlineformset_factory

from .models import Integrante, Projeto


class IntegranteForm(forms.ModelForm):
    class Meta:
        model = Integrante
        fields = ["nome", "matricula"]


IntegranteFormSet = inlineformset_factory(
    Projeto,
    Integrante,
    form=IntegranteForm,
    extra=2,
    can_delete=True,
)


class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = [
            "titulo",
            "resumo",
            "area",
            "orientador",
            "coorientador",
            "banner",
        ]
        help_texts = {
            "titulo": "Use um titulo descritivo com pelo menos 10 caracteres.",
            "resumo": "Explique a proposta em pelo menos 20 palavras.",
        }
