from django import forms
from .models import DoctorProfile, PatientProfile

class DoctorRegistrationForm(forms.ModelForm):
    # Overriding password to mask the input string safely in the UI
    passwd = forms.CharField(
        label="Password (Passwd)",
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Create password...',
            'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'
        })
    )

    class Meta:
        model = DoctorProfile
        fields = ['doctor_id', 'first_name', 'last_name', 'specialization', 'phone_number']
        
        widgets = {
            'doctor_id': forms.TextInput(attrs={'placeholder': 'Enter institutional ID...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First name...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'specialization': forms.TextInput(attrs={'placeholder': 'e.g., Dermatopathology...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'phone_number': forms.TextInput(attrs={'placeholder': 'Phone number...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
        }


class PatientRegistrationForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ['patient_id', 'first_name', 'last_name', 'gender', 'date_of_birth', 'email', 'phone_number', 'address']
        
        widgets = {
            'patient_id': forms.TextInput(attrs={'placeholder': 'Enter medical card ID...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'First name...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last name...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'gender': forms.Select(style='width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'),
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'style': 'width: 100%; padding: 7px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'email': forms.EmailInput(attrs={'placeholder': 'name@example.com', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'phone_number': forms.TextInput(attrs={'placeholder': 'Phone number...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
            'address': forms.TextInput(attrs={'placeholder': 'Street address, city, state...', 'style': 'width: 100%; padding: 8px 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 13px; box-sizing: border-box; background-color: #ffffff;'}),
        }