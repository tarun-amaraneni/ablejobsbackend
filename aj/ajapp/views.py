from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.urls import reverse
from .models import *
from .serializers import *
from django.utils import timezone
from datetime import timedelta
from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.urls import reverse
from .models import Employee
from .serializers import EmployeeSerializer
from django.utils import timezone
from datetime import timedelta
class EmployerSignupView(generics.CreateAPIView):
    queryset = Employer.objects.all()
    serializer_class = EmployerSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Save the employer to get the ID for the verification link
        employer = serializer.save()

        # Generate the verification link
        verification_link = self.generate_verification_link(employer)

        # Send the verification email
        self.send_verification_email(employer.email, verification_link)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def generate_verification_link(self, employer):
        token = employer.verification_token
        # Build the verification URL
        return self.request.build_absolute_uri(reverse('verify_employer_link', args=[token]))

    def send_verification_email(self, email, link):
        message = f'''
        <html>
            <body>
                <h2>Verify Your Email</h2>
                <p>Click the button below to verify your email address:</p>
                <a href="{link}" style="padding: 10px 15px; background-color: blue; color: white; text-decoration: none; border-radius: 5px;">
                    Verify Email
                </a>
                <p>This link will expire in 30 minutes.</p>
            </body>
        </html>
        '''
        send_mail(
            'Verify Your Email',
            'This is a plain text fallback message.',
            'saimuralilakkaraju98@gmail.com',  # Replace with your sender email
            [email],
            fail_silently=False,
            html_message=message,  # Send the email as HTML
        )

class VerifyEmployerLinkView(generics.GenericAPIView):
    def get(self, request, token):
        try:
            employer = Employer.objects.get(verification_token=token)
            # Check if the verification link has expired
            if timezone.now() - employer.token_created_at > timedelta(minutes=30):
                return Response({"error": "Verification link has expired."}, status=status.HTTP_400_BAD_REQUEST)

            # Activate the employer's account
            employer.is_active = True
            employer.save()
            return Response({"message": "Email verified successfully. Your employer account is now active."}, status=status.HTTP_200_OK)

        except Employer.DoesNotExist:
            return Response({"error": "Invalid verification link."}, status=status.HTTP_404_NOT_FOUND)
# views.py


class EmployeeSignupView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Save the employee to get the ID for the verification link
        employee = serializer.save()

        # Generate the verification link
        verification_link = self.generate_verification_link(employee)

        # Send the verification email
        self.send_verification_email(employee.email, verification_link)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def generate_verification_link(self, employee):
        token = employee.verification_token
        # Build the verification URL
        return self.request.build_absolute_uri(reverse('verify_employee_link', args=[token]))

    def send_verification_email(self, email, link):
        message = f'''
        <html>
            <body>
                <h2>Verify Your Email</h2>
                <p>Click the button below to verify your email address:</p>
                <a href="{link}" style="padding: 10px 15px; background-color: blue; color: white; text-decoration: none; border-radius: 5px;">
                    Verify Email
                </a>
                <p>This link will expire in 30 minutes.</p>
            </body>
        </html>
        '''
        send_mail(
            'Verify Your Email',
            message,
            'your_email@example.com',  # Replace with your sender email
            [email],
            fail_silently=False,
            html_message=message,
        )
# views.py (continuation)


class VerifyEmployeeLinkView(generics.GenericAPIView):
    def get(self, request, token):
        try:
            employee = Employee.objects.get(verification_token=token)
            if timezone.now() - employee.token_created_at > timedelta(minutes=30):
                return Response({"error": "Verification link has expired."}, status=status.HTTP_400_BAD_REQUEST)

            # Activate the employee's account
            employee.is_active = True
            employee.save()
            return Response({"message": "Email verified successfully. Your employee account is now active."}, status=status.HTTP_200_OK)

        except Employee.DoesNotExist:
            return Response({"error": "Invalid verification link."}, status=status.HTTP_404_NOT_FOUND)
# views.py


from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employer, Employee  # Import both models
from .serializers import EmployerSerializer, EmployeeSerializer  # Import your serializers
"""class LoginView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        employer = authenticate(request, email=email, password=password)
        if employer is not None:
            if not employer.is_active:
                return Response({"error": "Employer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(employer, is_employer=True)

        employee = authenticate(request, email=email, password=password)
        if employee is None:
            return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        if not employee.is_active:
            return Response({"error": "Employee account is not active."}, status=status.HTTP_403_FORBIDDEN)

        return self.generate_token_and_response(employee, is_employer=False)

    def generate_token_and_response(self, user, is_employer):
        details = {
            "id": user.code,
            "email": user.email,
            "is_active": user.is_active,
        }

        if is_employer:
            details.update({
                "company_name": user.company_name,
                "company_contact": user.company_contact,
                "company_website": user.company_website,
                "industry": user.industry,
                "location": user.location,
                "size_of_company": user.size_of_company,
                "fblink": user.fblink,
                "instalink": user.instalink,
                "linkedinlink": user.linkedinlink,
                "xlink": user.xlink,
                "company_logo":'/api'+ user.company_logo.url if user.company_logo else None,  # Get URL if exists
                "gst_file": '/api'+user.gst_file.url if user.gst_file else None,
                "pan": '/api'+user.pan.url if user.pan else None,
                "registration_certificate":'/api'+ user.registration_certificate.url if user.registration_certificate else None,
                "head_first_name": user.head_first_name,
                "head_last_name": user.head_last_name,
                "head_email": user.head_email,
                "head_contact": user.head_contact,
                "head_designation": user.head_designation,
                "job_role": user.job_role,
            })
        else:
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "contact": user.contact,
                "cv_link": user.cv_link,
            })

        refresh = RefreshToken.for_user(user)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": details
        }, status=status.HTTP_200_OK)"""
from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employer, Employee  # Import your models

class LoginView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        # First, try to authenticate as an Employer
        employer = Employer.objects.filter(email=email).first()
        if employer and employer.check_password(password):  # Validate password for Employer
            if not employer.is_active:
                return Response({"error": "Employer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(employer, is_employer=True)

        # If Employer authentication fails, try to authenticate as an Employee
        employee = Employee.objects.filter(email=email).first()
        if employee and employee.check_password(password):  # Validate password for Employee
            if not employee.is_active:
                return Response({"error": "Employee account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(employee, is_employer=False)

        # If both authentication attempts fail
        return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

    def generate_token_and_response(self, user, is_employer):
        details = {
            "email": user.email,
            "is_active": user.is_active,
        }

        if is_employer:
            details.update({
                "id": user.code,
                "company_name": user.company_name,
                "company_contact": user.company_contact,
                "company_size": user.company_size,
                "company_website": user.company_website,
                "industry": user.industry,
                "location": user.location,
                "size_of_company": user.size_of_company,
                "fblink": user.fblink,
                "instalink": user.instalink,
                "linkedinlink": user.linkedinlink,
                "xlink": user.xlink,
                "company_logo": '/api' + user.company_logo.url if user.company_logo else None,
                "gst_file": '/api' + user.gst_file.url if user.gst_file else None,
                "pan": '/api' + user.pan.url if user.pan else None,
                "registration_certificate": '/api' + user.registration_certificate.url if user.registration_certificate else None,
                "head_first_name": user.head_first_name,
                "head_last_name": user.head_last_name,
                "head_email": user.head_email,
                "head_contact": user.head_contact,
                "head_designation": user.head_designation,
                "job_role": user.job_role,
                "last_login": user.last_login,
            })
        else:
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "country": user.country,
                "state": user.state,
                "address": user.address,
                "college": user.college,
                "degree": user.degree,
                "field_of_study": user.field_of_study,
                "startdate": user.startdate,
                "enddate": user.enddate,
                "grade": user.grade,
                "activities": user.activities,
                "education_description": user.education_description,
                "jobrole": user.jobrole,
                "employment_type": user.employment_type,
                "companyname": user.companyname,
                "job_startdate": user.job_startdate,
                "job_enddate": user.job_enddate,
                "location": user.location,
                "location_type": user.location_type,
                "work_description": user.work_description,
                "skills": user.skills,
                "projecttitle": user.projecttitle,
                "projectstatus": user.projectstatus,
                "details_of_project": user.details_of_project,
                "disability": user.disability,
                "disability_percentage": user.disability_percentage,
                "disability_certificate": '/api' + user.disability_certificate.url if user.disability_certificate else None,
                "availability_of_work": user.availability_of_work,
                "languages_known": user.languages_known,
                "willing_to_relocate": user.willing_to_relocate,
                "last_login": user.last_login,  # Include last login time if available
            })

        refresh = RefreshToken.for_user(user)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": details
        }, status=status.HTTP_200_OK)

class JobCreateView(generics.CreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

    def perform_create(self, serializer):
        employer = self.request.user
        if isinstance(employer, Employer):
            job_instance = serializer.save(posted_by=employer)
            return Response(JobSerializer(job_instance).data, status=status.HTTP_201_CREATED)
        else:
            return Response({"error": "Invalid employer."}, status=status.HTTP_403_FORBIDDEN)

import uuid

class ForgotPasswordView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')

        # Check if the user is an employer or employee
        try:
            user = Employer.objects.get(email=email)
        except Employer.DoesNotExist:
            try:
                user = Employee.objects.get(email=email)
            except Employee.DoesNotExist:
                return Response({"error": "No user found with this email."}, status=status.HTTP_404_NOT_FOUND)

        # Generate a password reset token and save it
        user.verification_token = uuid.uuid4()
        user.token_created_at = timezone.now()
        user.save()

        # Generate the password reset link
        reset_link = self.generate_reset_link(user)

        # Send the password reset email with a button
        self.send_reset_email(email, reset_link)

        return Response({"message": "Password reset link has been sent to your email."}, status=status.HTTP_200_OK)

    def generate_reset_link(self, user):
        token = user.verification_token
        return self.request.build_absolute_uri(reverse('reset_password', args=[token]))

    def send_reset_email(self, email, link):
        message = f'''
        <html>
            <body>
                <h2>Forgot Password</h2>
                <p>Click the button below to reset your password:</p>
                <a href="{link}" style="padding: 10px 15px; background-color: red; color: white; text-decoration: none; border-radius: 5px;">
                    Reset Password
                </a>
                <p>This link will expire in 30 minutes.</p>
            </body>
        </html>
        '''
        send_mail(
            'Reset Your Password',
            'This is a plain text fallback message.',
            'your_email@example.com',  # Replace with your sender email
            [email],
            fail_silently=False,
            html_message=message,
        )

from rest_framework import generics, status
from rest_framework.response import Response
from django.utils import timezone
from .models import Employer, Employee
from django.contrib.auth.hashers import make_password
from .serializers import *
class ResetPasswordView(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer

    def post(self, request, token):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        new_password = serializer.validated_data['new_password']

        # Check if the user is an employer or employee based on the token
        try:
            user = Employer.objects.get(verification_token=token)
        except Employer.DoesNotExist:
            try:
                user = Employee.objects.get(verification_token=token)
            except Employee.DoesNotExist:
                return Response({"error": "Invalid or expired token."}, status=status.HTTP_404_NOT_FOUND)

        # Check if the token has expired
        if timezone.now() - user.token_created_at > timedelta(minutes=30):
            return Response({"error": "Verification link has expired."}, status=status.HTTP_400_BAD_REQUEST)

        # Update the user's password
        user.password = make_password(new_password)  # Hash the new password
        user.verification_token = uuid.uuid4()  # Generate a new token
        user.token_created_at = timezone.now()  # Update the timestamp
        user.save()

        return Response({"message": "Password has been reset successfully."}, status=status.HTTP_200_OK)
# ajapp/views.py

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Job
from .serializers import JobListSerializer  # Use the renamed JobListSerializer


from rest_framework import generics
from .models import Job
from .serializers import JobSerializer

class GetJobsView(generics.ListAPIView):
    serializer_class = JobSerializer

    def get_queryset(self):
        # You can add custom filtering logic here if needed
        return Job.objects.all()  # Return the queryset dynamically
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from .models import Job

class DeleteJobView(generics.DestroyAPIView):
    queryset = Job.objects.all()
    lookup_field = 'code'  # This allows deletion based on 'code'

    def delete(self, request, *args, **kwargs):
        # Retrieve the job using the code from URL
        try:
            job = self.get_object()
            job.delete()
            return Response({'message': 'Job deleted successfully.'}, status=status.HTTP_200_OK)
        except Job.DoesNotExist:
            return Response({'error': 'Job not found.'}, status=status.HTTP_404_NOT_FOUND)
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Job
from .serializers import JobSerializer

class EditJobView(generics.UpdateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    lookup_field = 'code'  # Use 'code' as the lookup field

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        job_code = kwargs.get('code')

        try:
            job = self.get_object()  # Fetch the job using 'code'
        except Job.DoesNotExist:
            return Response({'error': f'Job with code {job_code} not found.'}, status=status.HTTP_404_NOT_FOUND)

        # Use the serializer to validate and save the changes
        serializer = self.get_serializer(job, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return Response(serializer.data, status=status.HTTP_200_OK)