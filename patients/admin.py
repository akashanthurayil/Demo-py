from django.contrib import admin
from .models import PatientProfile, Appointment, MedicalHistory, Billing, HealthResource

@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'gender', 'mobile', 'dob')
    search_fields = ('user_username', 'user_email')
    list_filter = ('gender',)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'place', 'reason', 'doctor_name', 'date', 'time', 'doctor_fee')
    search_fields = ('name', 'place', 'doctor_name')
    list_filter = ('doctor_name', 'date')

@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ('patient', 'diagnosis', 'treatment_date')
    search_fields = ('patient_user_username', 'diagnosis')
    list_filter = ('treatment_date',)

@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = ('patient', 'service', 'amount', 'paid', 'billing_date')
    list_filter = ('paid', 'billing_date')

@admin.register(HealthResource)
class HealthResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'link')
    search_fields = ('title',)