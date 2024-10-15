from rest_framework import serializers
from .models import Employer
from rest_framework import serializers
from .models import Employee

from django.contrib.auth.hashers import make_password
class EmployerSerializer(serializers.ModelSerializer):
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
        return employer
# serializers.py

class EmployeeSerializer(serializers.ModelSerializer):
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
        return employee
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
