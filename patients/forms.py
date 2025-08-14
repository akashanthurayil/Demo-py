from django import forms
from django.contrib.auth.models import User
from .models import PatientProfile, Appointment
from django.contrib.auth.forms import UserCreationForm

class PatientRegisterForm(UserCreationForm):
    email = forms.EmailField()
    gender = forms.CharField(max_length=10)
    mobile = forms.CharField(max_length=15)
    dob = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'gender', 'mobile', 'dob', 'password1', 'password2']

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['name', 'age', 'place', 'reason']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter your age'}),
            'place': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your place'}),
            'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter reason for appointment'}),
        }