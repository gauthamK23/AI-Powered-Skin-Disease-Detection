
import os
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.files.storage import default_storage
from django.http import JsonResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt

from google import genai

from .models import DoctorProfile, PatientProfile
from .chat_utils import qa_chain


# ==========================================
# 1. GLOBAL INITIALIZATIONS & CONFIG
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / 'myproject' / 'skin_model.h5'

# Load the CNN model once when the Django application starts.
model = tf.keras.models.load_model(MODEL_PATH)


# Human-readable dictionary for the eight prediction classes.
CLASS_LABELS = {
    0: 'Actinic Keratosis (AK)',
    1: 'Basal Cell Carcinoma (BCC)',
    2: 'Benign Keratosis Lesion (BKL)',
    3: 'Dermatofibroma (DF)',
    4: 'Melanoma (MEL)',
    5: 'Melanocytic Nevi (NV)',
    6: 'Squamous Cell Carcinoma (SCC)',
    7: 'Vascular Lesion (VASC)'
}

# Class codes in the same order as the model output.
CODE_MAP = ['AK', 'BCC', 'BKL', 'DF', 'MEL', 'NV', 'SCC', 'VASC']


# ==========================================
# 2. CORE STATIC INFORMATIONAL PAGES
# ==========================================

def home_page(request):
    return render(request, 'main/index.html')


def about_page(request):
    return render(request, 'main/about.html')


def specialty_page(request):
    return render(request, 'main/specialty.html')


def contact_page(request):
    return render(request, 'main/contact.html')


# ==========================================
# 3. AUTHENTICATION (REGISTER & LOGIN)
# ==========================================

def register_page(request):

    if request.method == 'POST':

        profile_type = request.POST.get('profile_type')

        # ----------------------------------
        # Doctor Registration
        # ----------------------------------

        if profile_type == 'doctor':

            doctor_id = request.POST.get('doctor_id')
            fname = request.POST.get('first_name')
            lname = request.POST.get('last_name')
            specialization = request.POST.get('specialization')
            phno = request.POST.get('phone_number')
            passwd = request.POST.get('passwd')

            DoctorProfile.objects.create(
                doctor_id=doctor_id,
                first_name=fname,
                last_name=lname,
                specialization=specialization,
                phone_number=phno,
                password=make_password(passwd)
            )

            messages.success(
                request,
                "Doctor registration submitted successfully!"
            )

            return redirect('login')

        # ----------------------------------
        # Patient Registration
        # ----------------------------------

        elif profile_type == 'patient':

            patient_id = request.POST.get('patient_id')
            fname = request.POST.get('first_name')
            lname = request.POST.get('last_name')
            gender = request.POST.get('gender')
            dob = request.POST.get('date_of_birth')
            email = request.POST.get('email')
            phno = request.POST.get('phone_number')
            address = request.POST.get('address')

            PatientProfile.objects.create(
                patient_id=patient_id,
                first_name=fname,
                last_name=lname,
                gender=gender,
                date_of_birth=dob,
                email=email,
                phone_number=phno,
                address=address
            )

            messages.success(
                request,
                "Patient registration submitted successfully!"
            )

            return redirect('login')

    return render(request, 'main/register.html')


# --------------------------------------
# Login
# --------------------------------------

def login_page(request):

    if request.method == 'POST':

        login_type = request.POST.get('login_type')

        # ----------------------------------
        # Doctor Login
        # ----------------------------------

        if login_type == 'doctor':

            doctor_id = request.POST.get('doctor_id')
            passwd = request.POST.get('passwd')

            try:

                doctor = DoctorProfile.objects.get(
                    doctor_id=doctor_id
                )

                # Verify a hashed password.
                if check_password(passwd, doctor.password):

                    messages.success(
                        request,
                        f"Welcome back, Dr. {doctor.last_name}!"
                    )

                    return redirect('doctor_dashboard')

                # Upgrade an existing plaintext password.
                elif doctor.password == passwd:

                    doctor.password = make_password(passwd)

                    doctor.save(update_fields=['password'])

                    messages.success(
                        request,
                        f"Welcome back, Dr. {doctor.last_name}!"
                    )

                    return redirect('doctor_dashboard')

                else:

                    messages.error(
                        request,
                        "Invalid clinician password credentials."
                    )

            except DoctorProfile.DoesNotExist:

                messages.error(
                    request,
                    "No clinician profile found with that ID."
                )

        # ----------------------------------
        # Patient Login
        # ----------------------------------

        elif login_type == 'patient':

            patient_id = request.POST.get('patient_id')

            fname = (
                request.POST.get('fname')
                or request.POST.get('first_name')
            )

            lname = (
                request.POST.get('lname')
                or request.POST.get('last_name')
            )

            try:

                patient = PatientProfile.objects.get(
                    patient_id=patient_id
                )

                messages.success(
                    request,
                    f"Welcome back, {patient.first_name}!"
                )

                # Assign active patient session.
                request.session['authenticated_patient_id'] = (
                    patient.patient_id
                )

                return HttpResponseRedirect('/dashboard/patient/')

            except PatientProfile.DoesNotExist:

                messages.error(
                    request,
                    f"No patient profile found with ID: {patient_id}"
                )

        # ----------------------------------
        # Admin Login
        # ----------------------------------

        elif login_type == 'admin':

            admin_id = request.POST.get('admin_id')
            passwd = request.POST.get('passwd')

            # Existing credentials retained temporarily.
            # Replace with Django authentication before public deployment.

            if admin_id == 'admin123' and passwd == '123':

                messages.success(
                    request,
                    "Administrative access granted. Welcome, Admin!"
                )

                return redirect('admin_dashboard')

            else:

                messages.error(
                    request,
                    "Access Denied. Invalid administrator credentials."
                )

    return render(request, 'main/login.html')


# ==========================================
# 4. CLINICAL DASHBOARDS & ACTIONS
# ==========================================

def doctor_dashboard(request):

    latest_doctor = DoctorProfile.objects.last()

    assigned_patients = PatientProfile.objects.all()

    return render(
        request,
        'main/doctor_dashboard.html',
        {
            'doctor': latest_doctor,
            'patients': assigned_patients
        }
    )


def doctor_patient_details(request):

    patient_id = request.GET.get('patient_id')

    patient = None

    if patient_id:

        try:

            patient = PatientProfile.objects.get(
                patient_id=patient_id
            )

        except PatientProfile.DoesNotExist:

            messages.error(
                request,
                f"No patient file located under ID '{patient_id}'."
            )

            return redirect('doctor_dashboard')

    return render(
        request,
        'main/doctor_patient_details.html',
        {'patient': patient}
    )


# --------------------------------------
# Patient Dashboard and CNN Prediction
# --------------------------------------

def patient_dashboard(request):

    # Verify the patient has a custom portal session.
    if 'authenticated_patient_id' not in request.session:

        messages.error(
            request,
            "Please log in to access your portal session."
        )

        return redirect('login')

    session_id = request.session['authenticated_patient_id']

    try:

        patient_record = PatientProfile.objects.get(
            patient_id=session_id
        )

    except PatientProfile.DoesNotExist:

        # Clear an invalid session instead of displaying another patient.
        request.session.flush()

        messages.error(
            request,
            "Patient session is no longer valid. Please log in again."
        )

        return redirect('login')

    # ----------------------------------
    # Image Upload and Prediction
    # ----------------------------------

    if request.method == 'POST' and request.FILES.get('image'):

        file_obj = request.FILES['image']

        file_name = default_storage.save(
            file_obj.name,
            file_obj
        )

        file_path = default_storage.path(file_name)

        try:

            img = image.load_img(
                file_path,
                target_size=(224, 224)
            )

            img_array = image.img_to_array(img)

            img_array = np.expand_dims(
                img_array,
                axis=0
            )

            predictions = model.predict(img_array)

            top_index = np.argmax(predictions[0])

            confidence_score = (
                f"{predictions[0][top_index] * 100:.2f}%"
            )

            full_disease_name = CLASS_LABELS[top_index]

            short_category_code = CODE_MAP[top_index]

            # Store prediction information in the patient session.
            request.session['last_prediction'] = full_disease_name

            request.session['last_confidence'] = confidence_score

            request.session['last_code'] = short_category_code

            if os.path.exists(file_path):
                os.remove(file_path)

            return redirect('patient_result')

        except Exception:
            if os.path.exists(file_path):
                os.remove(file_path)

            messages.error(
                request,
                "Unable to process the uploaded image. Please try again."
            )

    return render(
        request,
        'main/patient_dashboard.html',
        {'profile_data': patient_record}
    )


# --------------------------------------
# Patient Prediction Result
# --------------------------------------

def patient_result(request):

    # Require an active patient session.
    if 'authenticated_patient_id' not in request.session:
        return redirect('login')

    prediction = request.session.get(
        'last_prediction',
        None
    )

    confidence = request.session.get(
        'last_confidence',
        None
    )

    category_code = request.session.get(
        'last_code',
        None
    )

    suggested_doctors = []

    if category_code:

        suggested_doctors = DoctorProfile.objects.filter(
            specialization__icontains=category_code
        )

    context = {
        'prediction': prediction,
        'confidence': confidence,
        'category_code': category_code,
        'suggested_doctors': suggested_doctors
    }

    return render(
        request,
        'main/patient_result.html',
        context
    )


# ==========================================
# 5. ADMINISTRATIVE TOOLS & ANALYTICS
# ==========================================

def admin_dashboard(request):

    return render(
        request,
        'main/admin_dashboard.html'
    )


def admin_dataset(request):

    return render(
        request,
        'main/admin_dataset.html'
    )


def admin_predictions(request):

    return render(
        request,
        'main/admin_predictions.html'
    )


def admin_report(request):

    total_doctors = DoctorProfile.objects.count()

    total_patients = PatientProfile.objects.count()

    male_patients = PatientProfile.objects.filter(
        gender='Male'
    ).count()

    female_patients = PatientProfile.objects.filter(
        gender='Female'
    ).count()

    other_patients = PatientProfile.objects.filter(
        gender='Other'
    ).count()

    return render(
        request,
        'main/admin_report.html',
        {
            'total_doctors': total_doctors,
            'total_patients': total_patients,
            'male_patients': male_patients,
            'female_patients': female_patients,
            'other_patients': other_patients,
        }
    )


# ==========================================
# 6. DISEASE INFORMATION
# ==========================================

def disease_detail(request):

    disease_name = request.GET.get(
        'disease',
        ''
    ).strip()

    display_title = disease_name.replace(
        '_',
        ' '
    ).title()

    disease_image_map = {

        'melanoma': 'melanoma.jpg',

        'melanocytic nevus': 'melanocytic_nevus.jpg',

        'basal cell carcinoma': 'basal_cell_carcinoma.jpg',

        'squamous cell carcinoma': 'squamous_cell_carcinoma.jpg',

        'actinic keratosis': 'actinic_keratosis.jpg',

        'benign keratosis': 'benign_keratosis.jpg',

        'benign keratosis lesion': 'benign_keratosis.jpg',

        'dermatofibroma': 'dermatofibroma.jpg',

        'vascular lesion': 'vascular_lesion.jpg',
    }

    lookup_key = disease_name.lower()

    if '(' in lookup_key:

        lookup_key = lookup_key.split('(')[0].strip()

    if (
        'lesion' in lookup_key
        and lookup_key not in disease_image_map
    ):

        lookup_key = lookup_key.replace(
            'lesion',
            ''
        ).strip()

    target_image = disease_image_map.get(
        lookup_key,
        'default_lesion.jpg'
    )

    context = {
        'disease_name': display_title,
        'image_filename': f"main/images/{target_image}",
    }

    return render(
        request,
        'main/disease_detail.html',
        context
    )


# ==========================================
# 7. GEMINI AI DISEASE INFORMATION
# ==========================================

def ask_gemini_about_disease(request):

    # Require an active patient session.
    if 'authenticated_patient_id' not in request.session:

        return JsonResponse(
            {
                'error': 'Unauthorized portal session access denied.'
            },
            status=401
        )

    MY_API_KEY = os.getenv("GOOGLE_API_KEY")

    if not MY_API_KEY:

        return JsonResponse(
            {
                'error': 'Google API key is not configured.'
            },
            status=500
        )

    try:

        client = genai.Client(
            api_key=MY_API_KEY
        )

    except Exception:

        return JsonResponse(
            {
                'error': 'Unable to initialize the AI service.'
            },
            status=500
        )

    suspected_disease = request.GET.get(
        'disease',
        'Melanocytic nevi (Common Mole)'
    )

    prompt = (
        f"Provide a 200-word educational overview of: "
        f"{suspected_disease}. Include a medical disclaimer."
    )

    try:

        response = client.models.generate_content(
            model='models/gemini-3.5-flash',
            contents=prompt,
        )

        return JsonResponse(
            {
                'success': True,
                'disease': suspected_disease,
                'ai_analysis': response.text
            }
        )

    except Exception:

        return JsonResponse(
            {
                'success': False,
                'error': 'Unable to generate the AI response. Please try again.'
            },
            status=500
        )


# ==========================================
# 8. MENTAL HEALTH / RAG CHATBOT
# ==========================================

def mental_health_page(request):

    return render(
        request,
        'main/mental_health.html'
    )


@csrf_exempt
def mental_health_chat(request):

    if request.method == 'POST':

        try:

            data = json.loads(request.body)

            user_message = data.get(
                'message',
                ''
            )

            page_context = data.get(
                'context',
                'No context'
            )

            # Combine page context and user message.
            full_prompt = (
                f"User is currently viewing: {page_context}. "
                f"User Question: {user_message}"
            )

            # Invoke the conversational retrieval QA chain.
            response = qa_chain.invoke(
                {
                    "question": full_prompt
                }
            )

            return JsonResponse(
                {
                    'answer': response.get(
                        "answer",
                        "I'm sorry, I couldn't generate a response."
                    )
                }
            )

        except Exception:

            return JsonResponse(
                {
                    'error': 'Unable to process your message. Please try again.'
                },
                status=500
            )

    return JsonResponse(
        {
            'error': 'Invalid request method'
        },
        status=405
    )


# ==========================================
# 9. TRIAL PAGE
# ==========================================

def trial_view(request):

    return render(
        request,
        'main/trial.html'
    )
