from django.contrib import admin
from django.contrib.auth.models import User, Group
from .models import DoctorProfile, PatientProfile

# 1. Unregister the built-in tables so they vanish from the admin panel
try:
    admin.site.unregister(User)
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass

# 2. Keep only your actual clinical data tables visible
admin.site.register(DoctorProfile)
admin.site.register(PatientProfile)