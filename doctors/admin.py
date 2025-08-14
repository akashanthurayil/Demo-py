from django.contrib import admin
from .models import DoctorProfile

@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'available_days', 'available_time')
    search_fields = ('user__username', 'specialization')
    list_filter = ('specialization',)