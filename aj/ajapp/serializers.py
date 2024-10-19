from rest_framework import serializers
from .models import Employer
from rest_framework import serializers
from .models import *

from django.contrib.auth.hashers import make_password
"""class EmployerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employer
        fields = [
            'company_name','company_contact','email','company_size','head_first_name','head_last_name','head_email','head_contact','password','is_active','verification_token', ]

        extra_kwargs = {
            'verification_token': {'read_only': True},  # Ensure this is read-only
            'is_active': {'read_only': True},
            'password': {'write_only': True},  # Ensure password is write-only
            # Ensure is_active is set internally
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        # Create the employer instance without the verification_token
        employer = Employer(**validated_data)
        employer.save()
        return employer"""
# serializers.py
from rest_framework import serializers
from .models import Employer
from django.contrib.auth.hashers import make_password

class EmployerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)  # Make sure to include password as a field

    class Meta:
        model = Employer
        fields = [
            'company_name', 'company_contact', 'email', 'company_website', 'industry', 
            'location', 'fblink', 'instalink', 'linkedinlink', 'xlink',
            'company_logo', 'gst_file', 'pan', 'registration_certificate',
            'head_first_name', 'head_last_name', 'head_email', 'head_contact', 'head_designation',
            'password'  ,"company_size"# Add password to fields
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')  # Get the password from validated_data
        validated_data['password'] = make_password(password)  # Hash the password
        employer = Employer(**validated_data)  # Create the Employer instance
        employer.save()  # Save the instance
        return employer

"""class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'email', 'mobile_number', 'country', 'state', 'password', 'address', 'is_active','verification_token',]
        extra_kwargs = {
            'verification_token': {'read_only': True},  # Ensure this is read-only
            'is_active': {'read_only': True},
            'password': {'write_only': True},# Ensures password is not readable
        }

    def create(self, validated_data):
        # Here you can add password hashing logic
        validated_data['password'] = make_password(validated_data['password'])
        employee = Employee(**validated_data)
        employee.save()
        return employee"""
class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 'country', 'state', 'password', 'address',
            'college', 'degree', 'field_of_study', 'startdate', 'enddate', 'grade', 'activities', 'education_description',
            'jobrole', 'employment_type', 'companyname', 'job_startdate', 'job_enddate', 'location', 'location_type', 'work_description',
            'skills', 'projecttitle', 'projectstatus', 'details_of_project',
            'disability',  'disability_certificate',
            'availability_of_work', 'languages_known', 'willing_to_relocate',
            'is_active', 'verification_token'
        ]
        extra_kwargs = {
            'verification_token': {'read_only': True},
            'is_active': {'read_only': True},
            'password': {'write_only': True},  # Ensures password is not readable
        }

    def create(self, validated_data):
        # Password hashing
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)

from django.contrib.auth.hashers import make_password
from rest_framework import serializers

from rest_framework import serializers

class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(max_length=128)
    confirm_password = serializers.CharField(max_length=128)

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("New password and confirmation password do not match.")
        return data
from rest_framework import serializers
from .models import Job

class JobSerializer(serializers.ModelSerializer):
    posted_by = serializers.CharField(read_only=True)  # Keep posted_by read-only

    class Meta:
        model = Job
        fields = '__all__'
# ajapp/serializers.py

from rest_framework import serializers
from .models import Job

class JobListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'  # Fetch all fields for job listing
    def update(self, instance, validated_data):
        # Ensure the 'code' field is not modified
        validated_data.pop('code', None)
        return super().update(instance, validated_data)
from rest_framework import generics
from .models import Job  # Assuming Job is your model
from .serializers import JobSerializer

class GetJobsView(generics.ListAPIView):
    queryset = Job.objects.all()  # Define the queryset
    serializer_class = JobSerializer
# serializers.py

from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Trainer

class TrainerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Trainer
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 
            'location_type', 'address', 'job_title', 'job_startdate', 
            'job_enddate', 'job_location', 'company_name', 
            'willing_to_relocate', 'startdate', 'enddate', 'grade', 
            'languages_known', 'field_of_study', 'qualification', 
            'availability_of_work', 'experience', 'disability_related', 
            'work_description', 'education_description', 'skills', 
            'aadhaar_card', 'pan_card', 'resume', 'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        trainer = Trainer(**validated_data)
        trainer.save()
        return trainer

from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Volunteer

class VolunteerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Volunteer
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 
            'state', 'address', 'no_of_hours', 'purpose', 
            'company_name', 'job_title', 'disability_related', 
            'skills', 'availability_of_work', 'aadhaar_card', 
            'pan_card', 'resume', 'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        volunteer = Volunteer(**validated_data)
        volunteer.save()
        return volunteer
