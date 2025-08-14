from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_doctor, name='doctor_register'),
    path('login/', views.login_doctor, name='doctor_login'),
    path('logout/', views.logout_doctor, name='doctor_logout'),
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('edit-profile/',views.edit_doctor_profile, name='edit_doctor_profile'),
    path('add-medical-history/',views.add_medical_history, name='add_medical_history'),
    path('edit-medical-history/<int:pk>/', views.edit_medical_history, name='edit_medical_history'),
]