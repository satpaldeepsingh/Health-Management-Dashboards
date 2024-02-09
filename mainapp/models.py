from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin 
from django.utils import timezone  
from django.utils.translation import gettext_lazy as _  
from .manager import CustomUserManager
from django.conf import settings

class CommonFields(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Roles(CommonFields):
    role_name = models.CharField(max_length=255, null=True, blank=True)

class User(AbstractBaseUser,PermissionsMixin,CommonFields):
    role_id = models.ForeignKey(Roles, on_delete = models.CASCADE,null=True, blank=True)
    name = models.CharField(max_length=255,null=True, blank=True)
    email = models.EmailField(_('email'),null=True, blank=True)
    password = models.CharField(max_length=255,null=True, blank=True)
    country_code = models.CharField(max_length=255, null=True, blank=True)
    phone_number = models.CharField(max_length=255)
    dob = models.DateField(max_length=20, null=True, blank=True)
    age = models.CharField(max_length=255,null=True, blank=True)
    gender = models.CharField(max_length=255,null=True, blank=True)
    address = models.CharField(max_length=255,null=True, blank=True)
    longitude = models.FloatField(max_length=255,null=True, blank=True)
    latitude = models.FloatField(max_length=255,null=True, blank=True)
    image = models.ImageField(upload_to='user/',max_length=255,null=True, blank=True)
    otp = models.IntegerField(null=True, blank=True)
    otp_start_time = models.DateTimeField(null=True, blank=True)
    is_superuser = models.BooleanField(default=False, null=True, blank=True)
    is_staff 	= models.BooleanField(default=False)
    is_active 	= models.BooleanField(default=True)
    
    USERNAME_FIELD ='id'
    objects = CustomUserManager()

    def __str__(self):
        return self.phone_number


class Family_members(CommonFields):
    parent = models.ForeignKey(User, on_delete = models.CASCADE, related_name="parent")
    child = models.ForeignKey(User, on_delete = models.CASCADE, related_name="child")
    relationship = models.CharField(max_length=20, null=True, blank=True)

class Physical_details(CommonFields):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    key = models.CharField(max_length=20, null=True, blank=True)
    value = models.CharField(max_length=20, null=True, blank=True)


class Registration_requests(CommonFields):
    STATUS_CHOICES = [
        ('processing', 'Processing'),
        ('done', 'Done'),
    ]
    verification_status = models.BooleanField(default=False)
    onboard_status = models.CharField(max_length=20, choices=STATUS_CHOICES, null=True, blank=True)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)

class Registration_request_documents(CommonFields):
    document_type = models.CharField(max_length=255, null=True, blank=True)
    document_file = models.FileField(upload_to="regis_doc_file/",max_length=255, null=True, blank=True)
    registration_requests_id = models.ForeignKey(Registration_requests, on_delete = models.CASCADE)

class Chemists(CommonFields):
    agent_id = models.IntegerField(null=True, blank=True)
    registration_requests_id = models.ForeignKey(Registration_requests, on_delete = models.CASCADE)
    store_name = models.CharField(max_length=255,null=True, blank=True)
    store_pic = models.CharField(max_length=255,null=True, blank=True)
    store_logo = models.CharField(max_length=255,null=True, blank=True)
    store_address = models.CharField(max_length=255,null=True, blank=True)
    operating_hours = models.CharField(max_length=255,null=True, blank=True)
    # services = models.CharField(max_length=255,null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)
    admin_fees_percentage = models.IntegerField(null=True, blank=True)

class Specialities(CommonFields):
    name = models.CharField(max_length=255,null=True, blank=True)
    image = models.ImageField(upload_to='speciality/', max_length=255,null=True, blank=True)

class Hospital(CommonFields):
    name = models.CharField(max_length = 255,null=True, blank=True)
    address = models.CharField(max_length = 255,null=True, blank=True)
    image = models.ImageField(upload_to="hospital/",max_length = 255,null=True, blank=True)
    established = models.CharField(max_length = 255,null=True, blank=True)
    verification_status = models.BooleanField(default=False)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)
    agent_id = models.ForeignKey(User, on_delete = models.CASCADE, related_name="hospital_agent_id")

class Hospital_rating(CommonFields):
    hospital = models.ForeignKey(Hospital, on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    rating = models.FloatField(max_length=255,null=True, blank=True)
    review = models.CharField(max_length=255,null=True, blank=True)

class Doctors(CommonFields):
    registration_requests_id = models.ForeignKey(Registration_requests, on_delete = models.CASCADE)
    about = models.CharField(max_length=255,null=True, blank=True)
    speciality_id = models.ForeignKey(Specialities, on_delete = models.CASCADE)
    address = models.CharField(max_length=255,null=True, blank=True)
    years_of_experience = models.IntegerField(null=True, blank=True)
    education = models.CharField(max_length=255,null=True, blank=True)
    fees = models.CharField(max_length=255,null=True, blank=True)
    availability_date_time = models.JSONField(max_length=255,null=True, blank=True)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE, related_name="user_id")
    agent_id = models.ForeignKey(User, on_delete = models.CASCADE, related_name="agent_id")
    hospital_id = models.ForeignKey(Hospital, on_delete = models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to='doctor/' ,max_length=255,null=True, blank=True)
    availability_status = models.BooleanField(default=False,null=True, blank=True)
    voice_call_fees = models.IntegerField(null=True, blank=True)
    video_call_fees = models.IntegerField(null=True, blank=True)
    invisit_fees = models.IntegerField(null=True, blank=True)
    admin_fees_percentage = models.IntegerField(null=True, blank=True)

class Doctor_experience(CommonFields):
    institute_name = models.CharField(max_length=255,null=True, blank=True)
    department = models.CharField(max_length=255,null=True, blank=True)
    designation = models.CharField(max_length=255,null=True, blank=True)
    employment_period = models.CharField(max_length=255,null=True, blank=True)
    doctor = models.ForeignKey(Doctors, on_delete = models.CASCADE)

class Doctor_availability(CommonFields):
    doctor_id = models.ForeignKey(Doctors, on_delete = models.CASCADE)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    availability_status = models.BooleanField(default=False,null=True, blank=True)

class Doctor_rating(CommonFields):
    doctor = models.ForeignKey(Doctors, on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    rating = models.FloatField(max_length=255,null=True, blank=True)
    review = models.CharField(max_length=255,null=True, blank=True)

class Countries(CommonFields):
    code = models.IntegerField(null=True, blank=True)
    name = models.CharField(max_length=255,null=True, blank=True)
    continent_name = models.CharField(max_length=255,null=True, blank=True)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)

class Payment_details(CommonFields):
    card = models.CharField(max_length=255,null=True, blank=True)
    upi_id = models.CharField(max_length=255,null=True, blank=True)
    bank_details = models.CharField(max_length=255,null=True, blank=True)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)

class Patient_medical_records(CommonFields):
    medical_history_files = models.JSONField(max_length=255,null=True, blank=True)
    prescriptions = models.JSONField(max_length=1000,null=True, blank=True)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)

class Store_documents(CommonFields):
    document_type = models.CharField(max_length=255,null=True, blank=True)
    document_name = models.CharField(max_length=255,null=True, blank=True)
    chemists_id = models.ForeignKey(Chemists, on_delete = models.CASCADE)

class Medicines(CommonFields):
    chemist_id = models.ForeignKey(Chemists, on_delete = models.CASCADE)
    name = models.CharField(max_length=255,null=True, blank=True)
    price = models.IntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='medicines/' ,max_length=255, null=True, blank=True)


MEDICINE_ORDER_CHOICES = [('completed', 'Completed'),  ('cancelled', 'Cancelled'),  ('pending', 'Pending')]
class Medicine_orders(CommonFields):
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)
    chemist_id = models.ForeignKey(Chemists, on_delete = models.CASCADE)
    medicines =  models.JSONField(max_length=1000, null=True, blank=True)
    billing_address = models.CharField(max_length=255,null=True, blank=True)
    order_status = models.CharField(choices=MEDICINE_ORDER_CHOICES, max_length=255, null=True, blank=True)
    payment_type = models.CharField(max_length=255,null=True, blank=True)
    total_quantity = models.IntegerField(null=True, blank=True)
    customer_feedback = models.CharField(max_length=255,null=True, blank=True)
    transaction_id = models.CharField(max_length=255,null=True, blank=True)
    total_amount = models.IntegerField(null=True, blank=True)
    currency = models.CharField(max_length=255,null=True, blank=True)
    payment_details = models.CharField(max_length=255,null=True, blank=True)


# class Prescription(CommonFields):
#     appointment_id = models.ForeignKey(Appointments, on_delete = models.CASCADE)
#     medicine_name = models.CharField(max_length = 255,null=True, blank=True)
#     units = models.CharField(max_length = 255,null=True, blank=True)
#     morning_day_night = models.CharField(max_length = 255,null=True, blank=True)
#     medicine_dosage_day = models.CharField(max_length = 255,null=True, blank=True)
#     total_days = models.CharField(max_length = 255,null=True, blank=True)
#     Prescription_date = models.DateField(null=True, blank=True)
#     Prescription_file = models.CharField(max_length = 255,null=True, blank=True)


class Settings(CommonFields):
    app_id = models.IntegerField(null=True, blank=True)
    notifications = models.IntegerField(null=True, blank=True)
    other_settings = models.IntegerField(null=True, blank=True)


class Symptoms(CommonFields):
    name = models.CharField(max_length = 255,null=True, blank=True)
    image = models.ImageField(upload_to='symptom/', null=True, blank=True)
    speciality_id = models.ForeignKey(Specialities, on_delete = models.CASCADE)

class Banner(CommonFields):
    image = models.ImageField(upload_to="banner/",null=True, blank=True)
    category_name = models.CharField(max_length = 255, null=True, blank=True)
    category_id = models.CharField(max_length = 255, null=True, blank=True)


class Hospital_Department(CommonFields):
    hospital = models.ForeignKey(Hospital, on_delete = models.CASCADE)
    speciality = models.ForeignKey(Specialities, on_delete = models.CASCADE)

class Lab_centers(CommonFields):
    name = models.CharField(max_length=255,null=True, blank=True)
    image = models.ImageField(upload_to='lab_center/',max_length=255,null=True, blank=True)
    admin_fees_percentage = models.IntegerField(null=True, blank=True)


class Lab_center_rating(CommonFields):
    lab_center = models.ForeignKey(Lab_centers, on_delete = models.CASCADE)
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    rating = models.IntegerField(null=True, blank=True)
    review = models.CharField(max_length=255,null=True, blank=True)


class Lab_test_categories(CommonFields):
    name = models.CharField(max_length=255,null=True, blank=True)

class Lab_tests(CommonFields):
    category_id = models.ForeignKey(Lab_test_categories, on_delete = models.CASCADE)
    name = models.CharField(max_length=255,null=True, blank=True)
    image = models.ImageField(upload_to='lab_test/',max_length=255,null=True, blank=True)

class Lab_to_test(CommonFields):
    lab_center_id = models.ForeignKey(Lab_centers, on_delete = models.CASCADE)
    test_id = models.ForeignKey(Lab_tests, on_delete = models.CASCADE)
    price = models.IntegerField(null=True, blank=True)

BOOKING_STATUS_CHOICES = [
    ('booked', 'Booked'), ('completed', 'Completed'),
    ('rescheduled', 'Rescheduled'), ('cancelled', 'Cancelled'), 
    ('pending', 'Pending'),
]
class Lab_appointments(CommonFields):
    lab_center_id = models.ForeignKey(Lab_centers, on_delete = models.CASCADE)
    test_id = models.ForeignKey(Lab_tests, on_delete = models.CASCADE)
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)
    appointment_date = models.DateTimeField(null=True, blank=True)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    test_reports = models.JSONField(max_length=1000, null=True, blank=True)
    booking_status = models.CharField(max_length=100, choices=BOOKING_STATUS_CHOICES,null=True, blank=True)
    appointment_summary = models.CharField(max_length=255,null=True, blank=True)

REPORT_STATUS_CHOICES = [('completed', 'Completed'), ('pending', 'Pending')]

class Lab_test_reports(CommonFields):
    lab_appointment_id = models.ForeignKey(Lab_appointments, on_delete = models.CASCADE)
    report = models.FileField(upload_to='lab_test_reports/',max_length=255, null=True, blank=True)
    status = models.CharField(max_length=100, choices=REPORT_STATUS_CHOICES, null=True, blank=True)

PAYMENT_STATUS_CHOICES = [('completed', 'Completed'), ('pending', 'Pending')]

class Lab_transactions(CommonFields):
    appointment_id = models.ForeignKey(Lab_appointments, on_delete = models.CASCADE)
    amount = models.JSONField(max_length=1000,null=True, blank=True)
    status = models.CharField(max_length=100, choices=PAYMENT_STATUS_CHOICES, null=True, blank=True)
    payment_method = models.CharField(max_length=255, null=True, blank=True)

class Lab_appointment_tests(CommonFields):
    appointment_id = models.ForeignKey(Lab_appointments, on_delete = models.CASCADE)
    test_id = models.ForeignKey(Lab_tests, on_delete = models.CASCADE)


""" Doctor appointments """
class Doctor_appointments(CommonFields):    
    DR_STATUS_CHOICES = [ ('voice_call', 'Voice Call'), ('video_call', 'Video Call'), ('invisit', 'Invisit') ]
    user_id = models.ForeignKey(User, on_delete = models.CASCADE)
    doctor_id = models.ForeignKey(Doctors, on_delete = models.CASCADE)
    appointment_type = models.CharField(max_length=20,choices=DR_STATUS_CHOICES,null=True, blank=True)
    appointment_date = models.DateTimeField(null=True, blank=True)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    booking_status = models.CharField(max_length=100, choices=BOOKING_STATUS_CHOICES,null=True, blank=True)
    appointment_summary = models.CharField(max_length=255,null=True, blank=True)


# class Rescheduled_appointments(CommonFields):
#     appointment_id = models.ForeignKey(Appointments, on_delete = models.CASCADE)
#     reschedule_reason = models.DateTimeField(null=True, blank=True)
#     new_date = models.DateTimeField(null=True, blank=True)
#     new_start_time = models.TimeField(null=True, blank=True)
#     new_end_time = models.TimeField(null=True, blank=True)
#     status = models.IntegerField(null=True, blank=True)
#     summary = models.CharField(max_length = 500,null=True, blank=True)

class Doctor_transactions(CommonFields):
    appointment_id = models.ForeignKey(Lab_appointments, on_delete = models.CASCADE)
    amount = models.JSONField(max_length=1000,null=True, blank=True)
    status = models.CharField(max_length=100, choices=PAYMENT_STATUS_CHOICES, null=True, blank=True)
    payment_method = models.CharField(max_length=255, null=True, blank=True)


SLOT_CHOICES = [('morning', 'Morning'), ('afternoon', 'Afternoon'), ('evening', 'Evening')]
SLOT_STATUS = [('available', 'Available'), ('unavailable', 'Unavailable')]

class Doctor_slots(CommonFields):
    slot_type = models.CharField(max_length=100, choices=SLOT_CHOICES, null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=100, default="available", choices=SLOT_STATUS, null=True, blank=True)

class Lab_slots(CommonFields):
    slot_type = models.CharField(max_length=100, choices=SLOT_CHOICES, null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=100, default="available", choices=SLOT_STATUS, null=True, blank=True)