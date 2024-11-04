from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Employer, Employee, JobExperience, Education, Project, Job, Trainer, Volunteer

# Employer Serializer
class EmployerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Employer
        fields = [
            'company_name', 'company_contact', 'email', 'company_website', 'industry',
            'location', 'fblink', 'instalink', 'linkedinlink', 'xlink',
            'company_logo', 'gst_file', 'pan', 'registration_certificate',
            'head_first_name', 'head_last_name', 'head_email', 'head_contact', 
            'head_designation', 'password', 'company_size'
        ]
        extra_kwargs = {
            'verification_token': {'read_only': True},
            'is_active': {'read_only': True}
        }

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        return Employer.objects.create(**validated_data)


# Job Experience Serializer
class JobExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobExperience
        fields = [
            'job_role', 'employment_type', 'company_name',
            'start_date', 'end_date', 'location', 'location_type', 'work_description'
        ]


# Education Serializer
class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = [
            'degree_level', 'college', 'field_of_study',
            'start_date', 'end_date', 'percentage', 'description'
        ]


# Project Serializer
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'project_title', 'project_status',
            'project_description', 'start_date', 'end_date'
        ]


# Employee Serializer with Nested JobExperience, Education, and Project serializers
"""class EmployeeSerializer(serializers.ModelSerializer):
    job_experiences = JobExperienceSerializer(many=True)
    educations = EducationSerializer(many=True)
    projects = ProjectSerializer(many=True)
    password = serializers.CharField(write_only=True)
    disability_certificate = serializers.FileField(required=False)  # File field for disability certificate

    class Meta:
        model = Employee
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 'country', 'state', 
            'address', 'code', 'password', 'skills', 'disability', 'disability_certificate', 
            'availability_of_work', 'languages_known', 'willing_to_relocate', 
            'job_experiences', 'educations', 'projects', 'is_active', 'verification_token'
        ]
        extra_kwargs = {
            'verification_token': {'read_only': True},
            'is_active': {'read_only': True},
        }

    def create(self, validated_data):
        job_experiences_data = validated_data.pop('job_experiences')
        educations_data = validated_data.pop('educations')
        projects_data = validated_data.pop('projects')
        validated_data['password'] = make_password(validated_data['password'])

        employee = Employee.objects.create(**validated_data)

        for job_data in job_experiences_data:
            JobExperience.objects.create(employee=employee, **job_data)

        for education_data in educations_data:
            Education.objects.create(employee=employee, **education_data)

        for project_data in projects_data:
            Project.objects.create(employee=employee, **project_data)

        return employee
"""
class EmployeeSerializer(serializers.ModelSerializer):
    job_experiences = JobExperienceSerializer(many=True)
    educations = EducationSerializer(many=True)
    projects = ProjectSerializer(many=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Employee
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 'country', 'state', 
            'address', 'code', 'password', 'skills', 'disability', 
            'availability_of_work', 'languages_known', 'willing_to_relocate', 
            'job_experiences', 'educations', 'projects', 'is_active', 'verification_token'
        ]
        extra_kwargs = {
            'verification_token': {'read_only': True},
            'is_active': {'read_only': True},
        }

    def create(self, validated_data):
        job_experiences_data = validated_data.pop('job_experiences', [])
        educations_data = validated_data.pop('educations', [])
        projects_data = validated_data.pop('projects', [])
        validated_data['password'] = make_password(validated_data['password'])

        employee = Employee.objects.create(**validated_data)

        for job_data in job_experiences_data:
            JobExperience.objects.create(employee=employee, **job_data)

        for education_data in educations_data:
            Education.objects.create(employee=employee, **education_data)

        for project_data in projects_data:
            Project.objects.create(employee=employee, **project_data)

        return employee

# Reset Password Serializer
class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(max_length=128)
    confirm_password = serializers.CharField(max_length=128)

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("New password and confirmation password do not match.")
        return data


# Job Serializer
class JobSerializer(serializers.ModelSerializer):
    posted_by = serializers.CharField(read_only=True)

    class Meta:
        model = Job
        fields = '__all__'


# Job List Serializer for job listing with 'code' validation
class JobListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'

    def update(self, instance, validated_data):
        validated_data.pop('code', None)
        return super().update(instance, validated_data)


# Trainer Serializer
class TrainerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Trainer
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 'location_type', 
            'address', 'job_title', 'job_startdate', 'job_enddate', 'job_location', 
            'company_name', 'willing_to_relocate', 'startdate', 'enddate', 'grade', 
            'languages_known', 'field_of_study', 'qualification', 'availability_of_work', 
            'experience', 'disability_related', 'work_description', 'education_description', 
            'skills', 'aadhaar_card', 'pan_card', 'resume', 'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        return Trainer.objects.create(**validated_data)


# Volunteer Serializer
class VolunteerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Volunteer
        fields = [
            'first_name', 'last_name', 'email', 'mobile_number', 'state', 
            'address', 'no_of_hours', 'purpose', 'company_name', 'job_title', 
            'disability_related', 'skills', 'availability_of_work', 'aadhaar_card', 
            'pan_card', 'resume', 'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        return Volunteer.objects.create(**validated_data)
