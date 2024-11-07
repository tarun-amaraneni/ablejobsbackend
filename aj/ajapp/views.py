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
from django.core.exceptions import ValidationError
from rest_framework import exceptions  # Add this line

def check_email_exists(email):
    if Employer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Employer.")
    if Employee.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Employee.")
    if Trainer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Trainer.")
    if Volunteer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Volunteer.")

class EmployerSignupView(generics.CreateAPIView):
    queryset = Employer.objects.all()
    serializer_class = EmployerSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            check_email_exists(serializer.validated_data['email'])
        except ValidationError as e:
             raise exceptions.ValidationError({"email": str(e)})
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


"""class EmployeeSignupView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            check_email_exists(serializer.validated_data['email'])
        except ValidationError as e:
             raise exceptions.ValidationError({"email": str(e)})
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
        )"""
# views.py (continuation)

class EmployeeSignupView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            check_email_exists(serializer.validated_data['email'])
        except ValidationError as e:
             raise exceptions.ValidationError({"email": str(e)})
        
        # Save the employee
        employee = serializer.save()

        # Generate the verification link
        verification_link = self.generate_verification_link(employee)

        # Send the verification email
        self.send_verification_email(employee.email, verification_link)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def generate_verification_link(self, employee):
        token = employee.verification_token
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
# views.py

class TrainerSignupView(generics.CreateAPIView):
    queryset = Trainer.objects.all()
    serializer_class = TrainerSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            check_email_exists(serializer.validated_data['email'])
        except ValidationError as e:
             raise exceptions.ValidationError({"email": str(e)})
        trainer = serializer.save()
        verification_link = self.generate_verification_link(trainer)
        self.send_verification_email(trainer.email, verification_link)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def generate_verification_link(self, trainer):
        token = trainer.verification_token
        return self.request.build_absolute_uri(reverse('verify_trainer_link', args=[token]))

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
            'your_email@example.com',
            [email],
            fail_silently=False,
            html_message=message,
        )

# views.py (continuation)

class VerifyTrainerLinkView(generics.GenericAPIView):
    def get(self, request, token):
        try:
            trainer = Trainer.objects.get(verification_token=token)
            # Check if the verification link has expired
            if timezone.now() - trainer.token_created_at > timedelta(minutes=30):
                return Response({"error": "Verification link has expired."}, status=status.HTTP_400_BAD_REQUEST)

            # Activate the trainer's account
            trainer.is_active = True
            trainer.save()
            return Response({"message": "Email verified successfully. Your trainer account is now active."}, status=status.HTTP_200_OK)

        except Trainer.DoesNotExist:
            return Response({"error": "Invalid verification link."}, status=status.HTTP_404_NOT_FOUND)

class VolunteerSignupView(generics.CreateAPIView):
    queryset = Volunteer.objects.all()
    serializer_class = VolunteerSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            check_email_exists(serializer.validated_data['email'])
        except ValidationError as e:
             raise exceptions.ValidationError({"email": str(e)})
        volunteer = serializer.save()
        verification_link = self.generate_verification_link(volunteer)
        self.send_verification_email(volunteer.email, verification_link)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def generate_verification_link(self, volunteer):
        token = volunteer.verification_token
        return self.request.build_absolute_uri(reverse('verify_volunteer_link', args=[token]))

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
            'your_email@example.com',
            [email],
            fail_silently=False,
            html_message=message,
        )


# views.py (continuation)

class VerifyVolunteerLinkView(generics.GenericAPIView):
    def get(self, request, token):
        try:
            volunteer = Volunteer.objects.get(verification_token=token)
            # Check if the verification link has expired
            if timezone.now() - volunteer.token_created_at > timedelta(minutes=30):
                return Response({"error": "Verification link has expired."}, status=status.HTTP_400_BAD_REQUEST)

            # Activate the volunteer's account
            volunteer.is_active = True
            volunteer.save()
            return Response({"message": "Email verified successfully. Your volunteer account is now active."}, status=status.HTTP_200_OK)

        except Volunteer.DoesNotExist:
            return Response({"error": "Invalid verification link."}, status=status.HTTP_404_NOT_FOUND)


from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employer, Employee  # Import your models

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employer, Employee, Trainer, Volunteer  # Import your models

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Employee, Employer, Trainer, Volunteer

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
            return self.generate_token_and_response(employee, is_employee=True)

        # If Employee authentication fails, try to authenticate as a Trainer
        trainer = Trainer.objects.filter(email=email).first()
        if trainer and trainer.check_password(password):  # Validate password for Trainer
            if not trainer.is_active:
                return Response({"error": "Trainer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(trainer, is_trainer=True)

        # If Trainer authentication fails, try to authenticate as a Volunteer
        volunteer = Volunteer.objects.filter(email=email).first()
        if volunteer and volunteer.check_password(password):  # Validate password for Volunteer
            if not volunteer.is_active:
                return Response({"error": "Volunteer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(volunteer, is_volunteer=True)

        # If all authentication attempts fail
        return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

    def generate_token_and_response(self, user, is_employer=False, is_employee=False, is_trainer=False, is_volunteer=False):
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
                "user_role": user.user_role,
                "last_login": user.last_login,
            })
        elif is_employee:
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "country": user.country,
                "state": user.state,
                "address": user.address,
                "skills": user.skills,
                "user_role": user.user_role,
                "disability": user.disability,
                "disability_certificate": '/api' + user.disability_certificate.url if user.disability_certificate else None,
                "availability_of_work": user.availability_of_work,
                "languages_known": user.languages_known,
                "willing_to_relocate": user.willing_to_relocate,
                "last_login": user.last_login,
            })
            # Optionally, include job experiences, educations, and projects
            details['job_experiences'] = [{
                "job_role": exp.job_role,
                "employment_type": exp.employment_type,
                "company_name": exp.company_name,
                "start_date": exp.start_date,
                "end_date": exp.end_date,
                "location": exp.location,
                "location_type": exp.location_type,
                "work_description": exp.work_description,
                
            } for exp in user.job_experiences.all()]

            details['educations'] = [{
                "degree_level": edu.degree_level,
                "college": edu.college,
                "field_of_study": edu.field_of_study,
                "start_date": edu.start_date,
                "end_date": edu.end_date,
                "percentage": edu.percentage,
                "description": edu.description,
            } for edu in user.educations.all()]

            details['projects'] = [{
                "project_title": proj.project_title,
                "project_status": proj.project_status,
                "project_description": proj.project_description,
                "start_date": proj.start_date,
                "end_date": proj.end_date,
            } for proj in user.projects.all()]

        elif is_trainer:
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "user_role": user.user_role,
                "address": user.address,
                
                "willing_to_relocate": user.willing_to_relocate,
                
                "languages_known": user.languages_known,
                
                "qualification": user.qualification,
                "availability_of_work": user.availability_of_work,
                "experience": user.experience,
                
                
                "training_subject": user.training_subject,
                "skills": user.skills,
                "verification_token": str(user.verification_token),
                "code": user.code,
                "last_login": user.last_login,
            })
        elif is_volunteer:
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "state": user.state,
                "address": user.address,
                "no_of_hours": user.no_of_hours,
                "purpose": user.purpose,
               
                "availability_of_work": user.availability_of_work,
                "verification_token": str(user.verification_token),
                "code": user.code,
                "last_login": user.last_login,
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

from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.utils import timezone
from django.urls import reverse
import uuid
from .models import Employer, Employee, Trainer, Volunteer  # Make sure to import your models

class ForgotPasswordView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')

        # Check if the user is an employer, employee, trainer, or volunteer
        try:
            user = Employer.objects.get(email=email)
        except Employer.DoesNotExist:
            try:
                user = Employee.objects.get(email=email)
            except Employee.DoesNotExist:
                try:
                    user = Trainer.objects.get(email=email)
                except Trainer.DoesNotExist:
                    try:
                        user = Volunteer.objects.get(email=email)
                    except Volunteer.DoesNotExist:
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
from .models import Employer, Employee, Trainer, Volunteer  # Import your models
from django.contrib.auth.hashers import make_password
from .serializers import ResetPasswordSerializer
from datetime import timedelta
import uuid

class ResetPasswordView(generics.GenericAPIView):
    serializer_class = ResetPasswordSerializer

    def post(self, request, token):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        new_password = serializer.validated_data['new_password']

        # Check if the user is an employer, employee, trainer, or volunteer based on the token
        user = None
        try:
            user = Employer.objects.get(verification_token=token)
        except Employer.DoesNotExist:
            try:
                user = Employee.objects.get(verification_token=token)
            except Employee.DoesNotExist:
                try:
                    user = Trainer.objects.get(verification_token=token)
                except Trainer.DoesNotExist:
                    try:
                        user = Volunteer.objects.get(verification_token=token)
                    except Volunteer.DoesNotExist:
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
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

class GetEmployerPostedJobsView(generics.ListAPIView):
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Get the logged-in user from the request
        user = self.request.user

        # Ensure the user is linked to an Employer
        employer = get_object_or_404(Employer, email=user.email)

        # Filter jobs where the employer's code matches the `posted_by` field in Job
        return Job.objects.filter(posted_by__code=employer.code)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        
        if not queryset.exists():
            return Response({"detail": "No jobs found for this employer."}, status=status.HTTP_404_NOT_FOUND)

        # Serialize and return the job data
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Job

class DeactivateJobView(generics.UpdateAPIView):
    queryset = Job.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    lookup_field = 'code'  # Use 'code' as the lookup field

    def update(self, request, *args, **kwargs):
        job_code = kwargs.get('code')

        try:
            job = self.get_object()  # Fetch the job using 'code'
        except Job.DoesNotExist:
            return Response({'error': f'Job with code {job_code} not found.'}, status=status.HTTP_404_NOT_FOUND)

        # Deactivate the job by setting activation_status to False
        job.activation_status = False
        job.save()

        return Response({'detail': 'Job deactivated successfully.'}, status=status.HTTP_200_OK)
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Job, JobApplication, Employee

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Job, JobApplication, Employee

class ApplyJobView(generics.CreateAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        # Check if the authenticated user is in the Employee model
        try:
            employee = Employee.objects.get(id=request.user.id)
        except Employee.DoesNotExist:
            return Response(
                {'detail': 'Only employees are allowed to apply for jobs.'},
                status=status.HTTP_403_FORBIDDEN
            )

        job_code = request.data.get('job_code')
        job = get_object_or_404(Job, code=job_code)

        # Create or retrieve the job application if it already exists
        application, created = JobApplication.objects.get_or_create(
            job=job,
            employee=employee,
            defaults={'applied_status': True}
        )

        if not created:
            return Response({'detail': 'You have already applied for this job.'}, status=status.HTTP_400_BAD_REQUEST)

        # Serialize and return the application data
        serializer = self.get_serializer(application)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import JobApplication, Job
from .serializers import EmployeeSerializer  # You need to create this serializer

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import JobApplication, Employee
from .serializers import EmployeeSerializer

class AppliedCandidatesView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        job_code = self.kwargs['job_code']
        return Employee.objects.filter(jobapplication__job__code=job_code)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({"detail": "No candidates applied for this job."}, status=404)
        
        serializer = EmployeeSerializer(queryset, many=True)
        return Response(serializer.data)


from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

import logging

logger = logging.getLogger(__name__)

from rest_framework import generics
from rest_framework.exceptions import PermissionDenied
from .models import Employee
from .serializers import ResumeUploadSerializer
import logging
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied
from .models import Employee
from .serializers import ResumeUploadSerializer
import logging

logger = logging.getLogger(__name__)

class ResumeUploadView(generics.CreateAPIView):
    serializer_class = ResumeUploadSerializer

    def post(self, request, *args, **kwargs):
        # Check if the authenticated user is in the Employee model
        try:
            # Attempt to retrieve the employee using the user's email from the request
            employee = Employee.objects.get(email=request.user.email)
        except Employee.DoesNotExist:
            logger.error("User is not an employee.")
            raise PermissionDenied("Only employees can upload resumes.")

        # If the employee exists, proceed with the resume upload
        return super().post(request, *args, **kwargs)

    def perform_create(self, serializer):
        # Save the uploaded resume with the associated employee
        employee = Employee.objects.get(email=self.request.user.email)
        serializer.save(employee=employee)
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ResumeUpload, Employee
from .serializers import ResumeUploadSerializer  # Assuming you've created this serializer

class ResumeUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        # Get the user from the access token
        user = request.user

        # Find the Employee record based on the user's code
        try:
            employee = Employee.objects.get(code=user.code)
        except Employee.DoesNotExist:
            return Response(
                {"detail": "Employee not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Prepare data for ResumeUpload
        data = {
            "employee": employee.code,  # Use the code as the identifier
            "resume": request.FILES.get("resume"),
            "video_resume": request.FILES.get("video_resume")
        }

        # Serialize and validate the data
        serializer = ResumeUploadSerializer(data=data)
        if serializer.is_valid():
            serializer.save()  # Save the resume upload data
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details

class AppliedJobsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee using the access token
        try:
            employee = Employee.objects.get(id=self.request.user.id)
        except Employee.DoesNotExist:
            return Job.objects.none()  # Return an empty queryset if the employee does not exist

        # Filter JobApplications where applied_status is True and employee matches
        applied_jobs = JobApplication.objects.filter(
            employee=employee.code,  # using the employee's unique code
            applied_status=True
        ).values_list('job', flat=True)

        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=applied_jobs)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({"detail": "No applied jobs found."}, status=404)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details

class ShortlistedJobsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee using the access token
        try:
            employee = Employee.objects.get(id=self.request.user.id)
        except Employee.DoesNotExist:
            return Job.objects.none()  # Return an empty queryset if the employee does not exist

        # Filter JobApplications where shortlisted_status is True and employee matches
        shortlisted_jobs = JobApplication.objects.filter(
            employee=employee.code,  # using the employee's unique code
            shortlisted_status=True
        ).values_list('job', flat=True)

        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=shortlisted_jobs)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({"detail": "No shortlisted jobs found."}, status=404)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details

class OnboardedJobsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee using the access token
        try:
            employee = Employee.objects.get(id=self.request.user.id)
        except Employee.DoesNotExist:
            return Job.objects.none()  # Return an empty queryset if the employee does not exist

        # Filter JobApplications where onboarded_status is True and employee matches
        onboarded_jobs = JobApplication.objects.filter(
            employee=employee.code,  # using the employee's unique code
            onboarded_status=True
        ).values_list('job', flat=True)

        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=onboarded_jobs)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({"detail": "No onboarded jobs found."}, status=404)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
