from django.db import models
from django.contrib.auth.models import User
from patients.models import PatientProfile

DAYS_OF_WEEK = [
    ('Monday', 'Monday'),
    ('Tuesday', 'Tuesday'),
    ('Wednesday', 'Wednesday'),
    ('Thursday', 'Thursday'),
    ('Friday', 'Friday'),
]

SPECIALIZATION_CHOICES = [
    ('Cardiologist', 'Cardiologist'),
    ('Dermatologist', 'Dermatologist'),
    ('Neurologist', 'Neurologist'),
    ('Pediatrician', 'Pediatrician'),
    ('Orthopedic', 'Orthopedic'),
]

class DoctorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100, choices=SPECIALIZATION_CHOICES)
    available_days = models.CharField(max_length=100)  # Stored as comma-separated values
    available_time = models.CharField(max_length=50, help_text="e.g., 10:00 AM - 5:00 PM")

    def _str_(self):
        return self.user.username

class MedicalHistory(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='doctor_medical_histories')
    diagnosis = models.TextField()
    medications = models.TextField()
    allergies = models.TextField(blank=True, null=True)
    treatment_date = models.DateField()

    def _str_(self):
        return f"{self.patient.user.username} - {self.treatment_date}"