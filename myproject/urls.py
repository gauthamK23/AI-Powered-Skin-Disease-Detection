from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from main import views  # <-- CHANGE THIS! Tells Django to look inside your 'main' app folder

urlpatterns = [
    # Core Admin Panel Route
    path('admin/', admin.site.urls),
    
    # Core Website Pages
    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('specialty/', views.specialty_page, name='specialty'),  
    path('contact/', views.contact_page, name='contact'),      
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    
    # Core Dashboard Route Endpoints
    path('dashboard/doctor/', views.doctor_dashboard, name='doctor_dashboard'),
    path('dashboard/patient/', views.patient_dashboard, name='patient_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/patient/result/', views.patient_result, name='patient_result'),

    # Admin & Doctor Dashboard Workspace Utilities
    path('dashboard/admin/dataset/', views.admin_dataset, name='admin_dataset'),
    path('dashboard/admin/report/', views.admin_report, name='admin_report'),
    path('dashboard/admin/predictions/', views.admin_predictions, name='admin_predictions'),
    path('dashboard/doctor/patient-details/', views.doctor_patient_details, name='doctor_patient_details'),
    
    # Disease Deep Information Endpoints
    path('disease-info/', views.disease_detail, name='disease_detail'),
    
    # Gemini AI Core Integration Link
    path('api/ask-gemini/', views.ask_gemini_about_disease, name='ask_gemini'),

    path('api/mental-health-chat/', views.mental_health_chat, name='mental_health_chat'),
    path('mental-health/', views.mental_health_page, name='mental_health_page'),
    # In your urlpatterns list
    path('trial/', views.trial_view, name='trial'),
]

# Safeguard local media server uploads during active development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)