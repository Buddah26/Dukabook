from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Product, Customer, Order

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'quantity', 'discount_range']

class CreateUserform(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'products', 'total', 'status']
        widgets = {
            'customer': forms.TextInput(attrs={'class': 'form-control'}),
            'products': forms.TextInput(attrs={'class': 'form-control'}),
            'total': forms.NumberInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


class CombinedForm(forms.Form):
    name = forms.CharField()
    phone = forms.CharField()
    Receipt_No = forms.CharField()
    Good_purchased = forms.CharField()
    
    products = forms.CharField()
    total = forms.DecimalField(max_digits=10, decimal_places=2)
    status = forms.ChoiceField(choices=[('Delivered', 'Delivered'), ('Pending', 'Pending')])
    date_added = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

