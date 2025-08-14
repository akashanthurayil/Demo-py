from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import DoctorRegisterForm
from .models import DoctorProfile
from patients.models import Appointment, PatientProfile, MedicalHistory
from django.contrib.auth.models import User
from .forms import DoctorProfileForm
import ast
from .forms import MedicalHistoryForm
from django.contrib import messages


def register_doctor(request):
    if request.method == 'POST':
        form = DoctorRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            DoctorProfile.objects.create(
                user=user,
                specialization=form.cleaned_data['specialization']
            )
            return redirect('doctor_login')
    else:
        form = DoctorRegisterForm()
    return render(request, 'doctors/register.html', {'form': form})

def login_doctor(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('doctor_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'doctors/login.html', {'form': form})

@login_required
def logout_doctor(request):
    logout(request)
    return redirect('doctor_login')


@login_required
def doctor_dashboard(request):
    doctor = request.user

    # Get the doctor's profile
    try:
        doctor_profile = DoctorProfile.objects.get(user=doctor)
    except DoctorProfile.DoesNotExist:
        doctor_profile = None

    # Fix the available_days string
    available_days_cleaned = []
    if doctor_profile and doctor_profile.available_days:
        raw_days = doctor_profile.available_days.strip()

        # Try to parse if stored like a list string: "['Monday', 'Tuesday']"
        if raw_days.startswith("[") and raw_days.endswith("]"):
            try:
                available_days_cleaned = ast.literal_eval(raw_days)
            except (ValueError, SyntaxError):
                available_days_cleaned = [d.strip() for d in raw_days.split(",")]
        else:
            available_days_cleaned = [d.strip() for d in raw_days.split(",")]

    # Fetch appointments for the logged-in doctor
    appointments = Appointment.objects.filter(
        doctor_name__icontains=doctor.get_full_name()
    ) | Appointment.objects.filter(
        doctor_name=doctor.username
    )

    # Fetch all patient medical histories (optional: filter by patients under this doctor)
    histories = MedicalHistory.objects.all()

    return render(request, 'doctors/dashboard.html', {
        'user': doctor,
        'doctor_profile': doctor_profile,
        'appointments': appointments,
        'histories': histories,
        'available_days_list': available_days_cleaned,
    })


@login_required
def edit_doctor_profile(request):
    doctor = request.user
    try:
        profile = DoctorProfile.objects.get(user=doctor)
    except DoctorProfile.DoesNotExist:
        profile = DoctorProfile(user=doctor)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, instance=profile)
        if form.is_valid():
            prof = form.save(commit=False)
            # Convert multiple days to comma-separated string
            prof.available_days = ",".join(form.cleaned_data['available_days'])
            prof.save()
            return redirect('doctor_dashboard')
    else:
        # Split days back to list
        initial_days = profile.available_days.split(',') if profile.available_days else []
        form = DoctorProfileForm(instance=profile, initial={'available_days': initial_days})

    return render(request, 'doctors/edit_profile.html', {'form': form})



@login_required
def add_medical_history(request):
    if request.method == 'POST':
        username = request.POST.get('patient_username')
        try:
            patient_profile = PatientProfile.objects.get(user__username=username)
        except PatientProfile.DoesNotExist:
            messages.error(request, "No patient found with this username.")
            return redirect('add_medical_history')

        MedicalHistory.objects.create(
            patient=patient_profile,
            diagnosis=request.POST.get('diagnosis'),
            medications=request.POST.get('medications'),
            allergies=request.POST.get('allergies'),
            treatment_date=request.POST.get('treatment_date')
        )
        messages.success(request, "Medical history added successfully.")
        return redirect('doctor_dashboard')

    return render(request, 'doctors/medical_history.html')

@login_required
def edit_medical_history(request, pk):
    history = get_object_or_404(MedicalHistory, pk=pk)
    if request.method == 'POST':
        form = MedicalHistoryForm(request.POST, instance=history)
        if form.is_valid():
            form.save()
            return redirect('doctor_dashboard')
    else:
        form = MedicalHistoryForm(instance=history)
    return render(request, 'doctors/edit_medical_history.html', {'form': form})