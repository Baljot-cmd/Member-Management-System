from .models import members
from django import forms

class form(forms.ModelForm):
    class Meta:
        model = members
        fields = ['firstname','lastname','email','Phone']