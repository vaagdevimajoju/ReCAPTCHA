from django import forms
from .models import Studetails,Productdetail
class StudetailsForm(forms.ModelForm):
    class Meta:
        model = Studetails
        fields = ['username', 'password']
        widgets = {
            'username': forms.TextInput({'placeholder': 'Enter username'}),
            'password': forms.PasswordInput({'placeholder': 'Enter password'}),
        }
class ProductdetailForm(forms.ModelForm):
    class Meta:
        model = Productdetail
        fields = ['image']