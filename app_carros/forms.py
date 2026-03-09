from django import forms 
from .models import auto

class autoForms(forms.ModelForm):
    class Meta:
        model = auto
        fields = ['marca', 'modelo', 'año', 'precio']
        widgets = {
            'marca': forms.TextInput(attrs={'class': 'form-control'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control'}),
            'año': forms.NumberInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            
        }