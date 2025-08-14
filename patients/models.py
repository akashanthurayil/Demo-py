from django.db import models
from django.contrib.auth.models import User

class PatientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=10)
    mobile = models.CharField(max_length=15)
    dob = models.DateField()

    def __str__(self):  # ✅ Fix: should be __str, not _str
        return self.user.get_full_name() or self.user.username


class Appointment(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)

    # Filled by Patient
    name = models.CharField(max_length=100)  # Patient manually enters their name
    age = models.IntegerField()
    place = models.CharField(max_length=100)
    reason = models.TextField()

    # Assigned by Admin
    doctor_name = models.CharField(max_length=100, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    doctor_fee = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.doctor_name or 'Pending'} - {self.date or 'TBD'}"


class MedicalHistory(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    diagnosis = models.TextField()
    medications = models.TextField()
    allergies = models.TextField()
    treatment_date = models.DateField()

    def __str__(self):  # ✅ Fix: should be __str, not _str
        return f"{self.patient.user.username} - {self.treatment_date}"

class Billing(models.Model):
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    service = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)
    billing_date = models.DateField()

    def __str__(self):
        return f"{self.patient.user.username} - {self.service}"

class HealthResource(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    link = models.URLField()

    def __str__(self):
        return self.title