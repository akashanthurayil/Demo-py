from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_patient, name='patient_register'),
    path('login/', views.login_patient, name='patient_login'),
    path('logout/', views.logout_patient, name='patient_logout'),
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('medical-history/', views.view_medical_history, name='view_medical_history'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('view-appointments/', views.view_appointments, name='view_appointments'),
    path('billing-payments/', views.billing_payments, name='billing_payments')
]