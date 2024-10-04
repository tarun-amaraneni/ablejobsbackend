from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.urls import reverse
from .models import Employer
from .serializers import EmployerSerializer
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
from .models import Employer
from .serializers import EmployerSerializer
class EmployerLoginView(generics.GenericAPIView):
    serializer_class = EmployerSerializer  # You can create a specific serializer for login if needed.

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        # Authenticate the employer
        employer = authenticate(request, email=email, password=password)

        if employer is None:
            return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        if not employer.is_active:
            return Response({"error": "Account is not active."}, status=status.HTTP_403_FORBIDDEN)
        is_employer = employer.job_role == "Employer"
        # Create tokens
        refresh = RefreshToken.for_user(employer)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "is_employer": is_employer,
        }, status=status.HTTP_200_OK)
class EmployeeLoginView(generics.GenericAPIView):
    serializer_class = EmployeeSerializer

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        # Manually authenticate using Employee model
        try:
            employee = Employee.objects.get(email=email)
        except Employee.DoesNotExist:
            return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        # Check password
        if not employee.check_password(password):
            return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

        # Check if employee is active
        if not employee.is_active:
            return Response({"error": "Account is not active."}, status=status.HTTP_403_FORBIDDEN)

        # Generate tokens for Employee users
        refresh = RefreshToken.for_user(employee)
        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "is_employee": True,
        }, status=status.HTTP_200_OK)
