from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'mobile_number', 'operator', 'plan']
        labels = {'mobile_number': 'Mobile Number'}
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Arun Kumar'}),
            'mobile_number': forms.TextInput(attrs={'type': 'tel', 'placeholder': 'e.g. 9876543210'}),
            'operator': forms.TextInput(attrs={'placeholder': 'e.g. Jio, Airtel, Vi, BSNL'}),
            'plan': forms.TextInput(attrs={'placeholder': 'e.g. Rs. 299 / 28 days'}),
        }
