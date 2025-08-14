from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import PatientRegisterForm, AppointmentForm
from .models import PatientProfile, Appointment, MedicalHistory
from django.contrib.auth.decorators import login_required


def register_patient(request):
    if request.method == 'POST':
        form = PatientRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            PatientProfile.objects.create(
                user=user,
                gender=form.cleaned_data['gender'],
                mobile=form.cleaned_data['mobile'],
                dob=form.cleaned_data['dob']
            )
            return redirect('patient_login')
    else:
        form = PatientRegisterForm()
    return render(request, 'patients/register.html', {'form': form})

def login_patient(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('patient_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'patients/login.html', {'form': form})

@login_required
def logout_patient(request):
    logout(request)
    return redirect('patient_login')

@login_required
def patient_dashboard(request):
    patient_profile = PatientProfile.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=patient_profile).order_by('date', 'time')
    return render(request, 'patients/dashboard.html', {'appointments': appointments})

@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user.patientprofile
            appointment.save()
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'patients/book_appointment.html', {'form': form})


@login_required
def view_medical_history(request):
    patient_profile = PatientProfile.objects.get(user=request.user)
    histories = MedicalHistory.objects.filter(patient=patient_profile)
    return render(request, 'patients/medical_history.html', {'histories': histories})

@login_required
def billing_payments(request):
    return render(request, 'patients/billing_payments.html')

@login_required
def view_appointments(request):
    patient_profile = request.user.patientprofile
    appointments = Appointment.objects.filter(patient=patient_profile)
    return render(request, 'patients/view_appointments.html', {'appointments': appointments})