from django.forms import ModelForm
from .models import contact
from django import forms

class ContactForm(ModelForm):
    class Meta:
        model = contact
        fields = ['name', 'email', 'relation']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'relation': forms.Select(attrs={'class': 'form-control'}),
        }
