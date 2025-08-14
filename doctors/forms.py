from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import DoctorProfile, DAYS_OF_WEEK
from patients.models import MedicalHistory, PatientProfile

# Doctor Registration Form (used in register view — do not modify this if you want to keep registration intact)
class DoctorRegisterForm(UserCreationForm):
    email = forms.EmailField()
    specialization = forms.CharField(max_length=100)

    class Meta:
        model = User
        fields = ['username', 'email', 'specialization', 'password1', 'password2']

# Doctor Profile Edit Form (used only in dashboard profile edit)
class DoctorProfileForm(forms.ModelForm):
    available_days = forms.MultipleChoiceField(
        choices=DAYS_OF_WEEK,
        widget=forms.CheckboxSelectMultiple,
        required=True
    )
    available_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        required=True
    )

    class Meta:
        model = DoctorProfile
        fields = ['specialization', 'available_days', 'available_time']




class MedicalHistoryForm(forms.ModelForm):
    patient_username = forms.CharField(label='Patient Username')

    class Meta:
        model = MedicalHistory
        fields = ['patient_username', 'diagnosis', 'medications', 'allergies', 'treatment_date']

    def clean_patient_username(self):
        username = self.cleaned_data['patient_username']
        try:
            user = User.objects.get(username=username)
            return PatientProfile.objects.get(user=user)
        except User.DoesNotExist:
            raise forms.ValidationError("No user with that username.")
        except PatientProfile.DoesNotExist:
            raise forms.ValidationError("No patient profile for this user.")

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.patient = self.cleaned_data['patient_username']
        if commit:
            instance.save()
        return instance