from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Employer, Employee, JobExperience, Education, Project, Job, Trainer, Volunteer
import os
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
            'is_active': {'read_only': True},
            'gst_file': {'required': False},
            'pan': {'required': False},
            'registration_certificate': {'required': False},
            'company_logo': {'required': False},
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
        extra_kwargs = {
            'job_role': {'required': False},
            'employment_type': {'required': False},
            'company_name': {'required': False},
            'start_date': {'required': False},
            'end_date': {'required': False},
            'location': {'required': False},
            'location_type': {'required': False},
            'work_description': {'required': False},
        }



# Education Serializer
class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = [
            'degree_level', 'college', 'field_of_study',
            'start_date', 'end_date', 'percentage', 'description'
        ]
        extra_kwargs = {
            'degree_level': {'required': False},
            'college': {'required': False},
            'field_of_study': {'required': False},
            'start_date': {'required': False},
            'end_date': {'required': False},
            'percentage': {'required': False},
            'description': {'required': False},
        }



# Project Serializer
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            'project_title', 'project_status',
            'project_description', 'start_date', 'end_date'
        ]
        extra_kwargs = {
            'project_title': {'required': False},
            'project_status': {'required': False},
            'project_description': {'required': False},
            'start_date': {'required': False},
            'end_date': {'required': False},
        }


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
"""class EmployeeSerializer(serializers.ModelSerializer):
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

        return employee"""
"""class EmployeeSerializer(serializers.ModelSerializer):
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

    def update(self, instance, validated_data):
        # Update non-nested fields
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        instance.mobile_number = validated_data.get('mobile_number', instance.mobile_number)
        instance.country = validated_data.get('country', instance.country)
        instance.state = validated_data.get('state', instance.state)
        instance.address = validated_data.get('address', instance.address)
        instance.skills = validated_data.get('skills', instance.skills)
        instance.disability = validated_data.get('disability', instance.disability)
        instance.availability_of_work = validated_data.get('availability_of_work', instance.availability_of_work)
        instance.languages_known = validated_data.get('languages_known', instance.languages_known)
        instance.willing_to_relocate = validated_data.get('willing_to_relocate', instance.willing_to_relocate)

        # Handle job experiences
        job_experiences_data = validated_data.get('job_experiences', [])
        if job_experiences_data:
            existing_job_experiences = {je.id: je for je in instance.job_experiences.all()}
            for job_data in job_experiences_data:
                job_id = job_data.get('id')
                if job_id:
                    # Update existing job experience
                    job_experience = existing_job_experiences.get(job_id)
                    if job_experience:
                        for key, value in job_data.items():
                            setattr(job_experience, key, value)
                        job_experience.save()
                    else:
                        # Create new job experience if the ID is not found
                        JobExperience.objects.create(employee=instance, **job_data)
                else:
                    # Create new job experience if no ID is provided
                    JobExperience.objects.create(employee=instance, **job_data)

        # Handle educations
        educations_data = validated_data.get('educations', [])
        if educations_data:
            existing_educations = {education.id: education for education in instance.educations.all()}
            for education_data in educations_data:
                education_id = education_data.get('id')
                if education_id:
                    # Update existing education
                    education = existing_educations.get(education_id)
                    if education:
                        for key, value in education_data.items():
                            setattr(education, key, value)
                        education.save()
                    else:
                        # Create new education if the ID is not found
                        Education.objects.create(employee=instance, **education_data)
                else:
                    # Create new education if no ID is provided
                    Education.objects.create(employee=instance, **education_data)

        # Handle projects
        projects_data = validated_data.get('projects', [])
        if projects_data:
            existing_projects = {project.id: project for project in instance.projects.all()}
            for project_data in projects_data:
                project_id = project_data.get('id')
                if project_id:
                    # Update existing project
                    project = existing_projects.get(project_id)
                    if project:
                        for key, value in project_data.items():
                            setattr(project, key, value)
                        project.save()
                    else:
                        # Create new project if the ID is not found
                        Project.objects.create(employee=instance, **project_data)
                else:
                    # Create new project if no ID is provided
                    Project.objects.create(employee=instance, **project_data)

        # Save the instance (non-nested fields already saved)
        instance.save()
        return instance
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
        # Extract nested data
        job_experiences_data = validated_data.pop('job_experiences', [])
        educations_data = validated_data.pop('educations', [])
        projects_data = validated_data.pop('projects', [])

        # Create the employee instance
        validated_data['password'] = make_password(validated_data['password'])
        employee = Employee.objects.create(**validated_data)

        # Handle job experiences
        for job_data in job_experiences_data:
            JobExperience.objects.create(employee=employee, **job_data)

        # Handle educations
        for education_data in educations_data:
            Education.objects.create(employee=employee, **education_data)

        # Handle projects
        for project_data in projects_data:
            Project.objects.create(employee=employee, **project_data)

        return employee

    def update(self, instance, validated_data):
        # Update non-nested fields
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        instance.mobile_number = validated_data.get('mobile_number', instance.mobile_number)
        instance.country = validated_data.get('country', instance.country)
        instance.state = validated_data.get('state', instance.state)
        instance.address = validated_data.get('address', instance.address)
        instance.skills = validated_data.get('skills', instance.skills)
        instance.disability = validated_data.get('disability', instance.disability)
        instance.availability_of_work = validated_data.get('availability_of_work', instance.availability_of_work)
        instance.languages_known = validated_data.get('languages_known', instance.languages_known)
        instance.willing_to_relocate = validated_data.get('willing_to_relocate', instance.willing_to_relocate)

        # Handle job experiences
        job_experiences_data = validated_data.get('job_experiences', [])
        if job_experiences_data:
            existing_job_experiences = {je.id: je for je in instance.job_experiences.all()}
            for job_data in job_experiences_data:
                job_id = job_data.get('id')
                if job_id:
                    # Update existing job experience
                    job_experience = existing_job_experiences.get(job_id)
                    if job_experience:
                        for key, value in job_data.items():
                            setattr(job_experience, key, value)
                        job_experience.save()
                    else:
                        # Create new job experience if the ID is not found
                        JobExperience.objects.create(employee=instance, **job_data)
                else:
                    # Create new job experience if no ID is provided
                    JobExperience.objects.create(employee=instance, **job_data)

        # Handle educations
        educations_data = validated_data.get('educations', [])
        if educations_data:
            existing_educations = {education.id: education for education in instance.educations.all()}
            for education_data in educations_data:
                education_id = education_data.get('id')
                if education_id:
                    # Update existing education
                    education = existing_educations.get(education_id)
                    if education:
                        for key, value in education_data.items():
                            setattr(education, key, value)
                        education.save()
                    else:
                        # Create new education if the ID is not found
                        Education.objects.create(employee=instance, **education_data)
                else:
                    # Create new education if no ID is provided
                    Education.objects.create(employee=instance, **education_data)

        # Handle projects
        projects_data = validated_data.get('projects', [])
        if projects_data:
            existing_projects = {project.id: project for project in instance.projects.all()}
            for project_data in projects_data:
                project_id = project_data.get('id')
                if project_id:
                    # Update existing project
                    project = existing_projects.get(project_id)
                    if project:
                        for key, value in project_data.items():
                            setattr(project, key, value)
                        project.save()
                    else:
                        # Create new project if the ID is not found
                        Project.objects.create(employee=instance, **project_data)
                else:
                    # Create new project if no ID is provided
                    Project.objects.create(employee=instance, **project_data)

        # Save the instance (non-nested fields already saved)
        instance.save()
        return instance

# Reset Password Serializer
class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(max_length=128)
    confirm_password = serializers.CharField(max_length=128)

    def validate(self, data):
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError("New password and confirmation password do not match.")
        return data

"""
# Job Serializer
class JobSerializer(serializers.ModelSerializer):
    posted_by = serializers.CharField(read_only=True)

    class Meta:
        model = Job
        fields = '__all__'
"""
"""# Serializer to validate the Job data
class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            'job_title', 'company_name', 'employment_type', 'skills', 'department', 
            'industry', 'work_mode', 'state', 'location', 'description', 'salary_offered',
            'disability_eligible', 'experience_required', 'company_website', 
            'number_of_positions', 'notice_period', 'activation_status'
        ]"""
from rest_framework import serializers
from .models import Job

"""class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            'id', 'job_title', 'company_name', 'employment_type', 'skills', 
            'department', 'industry', 'work_mode', 'state', 'location', 
            'description', 'salary_offered', 'disability_eligible', 
            'experience_required', 'company_website', 'number_of_positions', 
            'notice_period', 'activation_status', 'posted_by'
        ]
        read_only_fields = ['posted_by']"""
class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'  
        read_only_fields = ['posted_date']# Ensure posted_by is included here

    # If you are overriding the `create` method, ensure that posted_by is not being excluded
    def create(self, validated_data):
        job = Job.objects.create(**validated_data)
        return job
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
            'first_name', 'last_name', 'email', 'mobile_number', 
            'address', 'state',
            'willing_to_relocate',  
            'languages_known', 'qualification', 'availability_of_work', 
            'experience', 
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
            'address', 'no_of_hours', 'purpose', 'availability_of_work', 'aadhaar_card', 
            'pan_card', 'resume', 'password'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['password'] = make_password(password)
        return Volunteer.objects.create(**validated_data)
from rest_framework import serializers
from .models import JobApplication

class JobApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = ['job', 'employee', 'applied_status', 'shortlisted_status', 'onboarded_status']
        read_only_fields = ['shortlisted_status', 'onboarded_status']
from rest_framework import serializers
from .models import *

from rest_framework import serializers



class ResumeUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeUpload
        fields = ['resume', 'video_resume']
        extra_kwargs = {
            'resume': {'required': False},  # Not required
            'video_resume': {'required': False},  # Not required
        }
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims based on user type
        if isinstance(user, Employee):
            token['user_type'] = 'Employee'
        elif isinstance(user, Employer):
            token['user_type'] = 'Employer'
        return token
from rest_framework import serializers
from .models import Admin  # Replace `your_app` with your app name
from django.contrib.auth.hashers import make_password

class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Admin
        fields = ['email', 'first_name', 'last_name', 'password', 'is_active']

    def validate_password(self, value):
        # Encrypt the password
        return make_password(value)
