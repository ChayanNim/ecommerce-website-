from django import forms
from .models import Employe
class Empform(forms.ModelForm):
    class Meta:
     model=Employe
     fields ="__all__"