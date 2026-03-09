from django.conf import settings
base_url = settings.BASE_URL
from .imports import *
def check_email_exists(email):
    if Employer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Employer.")
    if Employee.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Employee.")
    if Trainer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Trainer.")
    if Volunteer.objects.filter(email=email).exists():
        raise ValidationError("Email already registered as Volunteer.")
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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



#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
"""class LoginView(generics.GenericAPIView):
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
        print(f"User code: {user.code}")
        if is_employer:
            user_type = 'Employer'
            details.update({
                "id": user.code,
                "company_name": user.company_name,
                "company_contact": user.company_contact,
                "company_size": user.company_size,
                "company_website": user.company_website,
                "industry": user.industry,
                "location": user.location,
                
                
                "linkedinlink": user.linkedinlink,
                "profile_image": 'http://3.86.53.72:8000/api' + user.profile_image.url if user.profile_image else None,  # Added this line
                "company_logo": 'http://3.86.53.72:8000/api' + user.company_logo.url if user.company_logo else None,
                "gst_file": 'http://3.86.53.72:8000/api' + user.gst_file.url if user.gst_file else None,
                "pan": 'http://3.86.53.72:8000/api' + user.pan.url if user.pan else None,
                "registration_certificate": 'http://3.86.53.72:8000/api' + user.registration_certificate.url if user.registration_certificate else None,
                "head_first_name": user.head_first_name,
                "head_last_name": user.head_last_name,
                "head_email": user.head_email,
                "head_contact": user.head_contact,
                "head_designation": user.head_designation,
                "user_role": user.user_role,
                "last_login": user.last_login,
            })
        elif is_employee:
            user_type = 'Employee'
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
                "disability_certificate": 'http://3.86.53.72:8000/api' + user.disability_certificate.url if user.disability_certificate else None,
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
            user_type = 'Trainer'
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
            user_type = 'Volunteer'
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "state": user.state,
                "address": user.address,
                "no_of_hours": user.no_of_hours,
                "purpose": user.purpose,
                "user_role": user.user_role,
                "availability_of_work": user.availability_of_work,
                "verification_token": str(user.verification_token),
                "code": user.code,
                "last_login": user.last_login,
            })

        
        refresh = RefreshToken.for_user(user)
        access_token = refresh.access_token
        access_token['user_type'] = user_type
        print(access_token['user_type'])
        access_token['user_id'] = user.code
        return Response({
            "refresh": str(refresh),
            "access": str(access_token),
            "user": details
        }, status=status.HTTP_200_OK)"""
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken

class LoginView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        # Check if the user is 'admin' and the password is 'admin@123'
        admin = Admin.objects.filter(email=email).first()
        if admin and admin.check_password(password):
            if not admin.is_active:
                return Response({"error": "Admin account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(admin, is_admin=True)

        # Try to authenticate as an Employer
        employer = Employer.objects.filter(email=email).first()
        if employer and employer.check_password(password):
            if not employer.is_active:
                return Response({"error": "Employer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(employer, is_employer=True)

        # If Employer authentication fails, try to authenticate as an Employee
        employee = Employee.objects.filter(email=email).first()
        if employee and employee.check_password(password):
            if not employee.is_active:
                return Response({"error": "Employee account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(employee, is_employee=True)

        # If Employee authentication fails, try to authenticate as a Trainer
        trainer = Trainer.objects.filter(email=email).first()
        if trainer and trainer.check_password(password):
            if not trainer.is_active:
                return Response({"error": "Trainer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(trainer, is_trainer=True)

        # If Trainer authentication fails, try to authenticate as a Volunteer
        volunteer = Volunteer.objects.filter(email=email).first()
        if volunteer and volunteer.check_password(password):
            if not volunteer.is_active:
                return Response({"error": "Volunteer account is not active."}, status=status.HTTP_403_FORBIDDEN)
            return self.generate_token_and_response(volunteer, is_volunteer=True)

        # If all authentication attempts fail
        return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

    def generate_token_and_response(self, user,is_admin=False, is_employer=False, is_employee=False, is_trainer=False, is_volunteer=False):
        details = {
            "email": user.email,
            "is_active": user.is_active,
        }

        base_url = settings.BASE_URL  # Get the base URL from settings
        if is_admin:
            user_type = 'Admin'
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "created_at": user.created_at,
                "updated_at": user.updated_at,
                "user_role": 'Admin',
            })
        if is_employer:
            user_type = 'Employer'
            details.update({
                "id": user.code,
                "company_name": user.company_name,
                "company_contact": user.company_contact,
                "company_size": user.company_size,
                "company_website": user.company_website,
                "industry": user.industry,
                "location": user.location,
                "linkedinlink": user.linkedinlink,
                "company_logo": f'{base_url}' + user.company_logo.url if user.company_logo else None,
                "gst_file": f'{base_url}' + user.gst_file.url if user.gst_file else None,
                "pan": f'{base_url}' + user.pan.url if user.pan else None,
                "registration_certificate": f'{base_url}' + user.registration_certificate.url if user.registration_certificate else None,
                "head_first_name": user.head_first_name,
                "head_last_name": user.head_last_name,
                "head_email": user.head_email,
                "head_contact": user.head_contact,
                "head_designation": user.head_designation,
                "user_role": user.user_role,
                "last_login": user.last_login,
            })
        elif is_employee:
            user_type = 'Employee'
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
                "disability_certificate": f'{base_url}' + user.disability_certificate.url if user.disability_certificate else None,
                "availability_of_work": user.availability_of_work,
                "languages_known": user.languages_known,
                "willing_to_relocate": user.willing_to_relocate,
                "last_login": user.last_login,
            })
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
            user_type = 'Trainer'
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
            user_type = 'Volunteer'
            details.update({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "state": user.state,
                "address": user.address,
                "no_of_hours": user.no_of_hours,
                "purpose": user.purpose,
                "user_role": user.user_role,
                "availability_of_work": user.availability_of_work,
                "verification_token": str(user.verification_token),
                "code": user.code,
                "last_login": user.last_login,
            })

        refresh = RefreshToken.for_user(user)
        access_token = refresh.access_token
        access_token['user_type'] = user_type
        access_token['user_id'] = user.code
        return Response({
            "refresh": str(refresh),
            "access": str(access_token),
            "user": details
        }, status=status.HTTP_200_OK)

 # Make sure to import your models
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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


#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------




#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class GetJobsView(generics.ListAPIView):
    serializer_class = JobSerializer

    def get_queryset(self):
        # You can add custom filtering logic here if needed
        return Job.objects.all()  # Return the queryset dynamically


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

from rest_framework import status
from rest_framework.response import Response
from rest_framework import generics
from .models import Job

class DeactivateJobView(generics.UpdateAPIView):
    queryset = Job.objects.all()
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
"""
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

        return Response(serializer.data, status=status.HTTP_200_OK)"""

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.http import Http404  # Add this import
from .models import Job
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Custom JWT authentication

class JobEditView(generics.UpdateAPIView):
    authentication_classes = [CustomJWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer
    queryset = Job.objects.all()  # Queryset to fetch all jobs

    def get_object(self):
        # Get the job using 'code' from the URL parameter
        job_code = self.kwargs.get('code')  # Assuming job code is passed in the URL
        try:
            job = Job.objects.get(code=job_code)
            return job
        except Job.DoesNotExist:
            raise Http404  # If job not found, return a 404 error

    def update(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # This gets the authenticated user object from the token
        print(f"Authenticated user: {user}")  # Debugging line

        if user:
            user_code = user.code  # Use `user.code` as the `user_id` from the token
            print(f"User code from token: {user_code}")  # Debugging line

            # Add `posted_by` to request data
            job_data = request.data.copy()
            job_data['posted_by'] = user_code  # Set posted_by to the user code

            print(f"Job data before saving: {job_data}")  # Debugging line

            # Serialize and save the job data
            serializer = self.get_serializer(self.get_object(), data=job_data, partial=False)  # Update full object
            if serializer.is_valid():  # Check if the serializer data is valid
                job = serializer.save()  # Save the job
                print(f"Job updated: {job}")  # Debugging line

                # Return the serialized data as a response
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                print(f"Serializer errors: {serializer.errors}")  # Debugging line for validation errors
                return Response({"error": "Invalid job data."}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({"error": "User not authenticated."}, status=status.HTTP_401_UNAUTHORIZED)


#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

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



import logging

logger = logging.getLogger(__name__)


logger = logging.getLogger(__name__)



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




from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import ResumeUpload  # Assuming you have a ResumeUpload model
from .serializers import ResumeUploadSerializer
from .authentication import CustomJWTAuthentication

class ResumeUploadView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [CustomJWTAuthentication]

    def post(self, request):
        user = request.user

        if not isinstance(user, Employee):
            return Response({"error": "Only employees can upload resumes."}, status=status.HTTP_403_FORBIDDEN)

        # Validate the request data (file fields)
        resume = request.FILES.get('resume')
        video_resume = request.FILES.get('video_resume')

        if not resume and not video_resume:
            return Response({"error": "At least one resume file is required."}, status=status.HTTP_400_BAD_REQUEST)

        # Check if a ResumeUpload already exists for the employee
        existing_resume_upload = ResumeUpload.objects.filter(employee=user).first()

        if existing_resume_upload:
            # If the resume exists, update the existing entry with the new files
            existing_resume_upload.resume = resume if resume else existing_resume_upload.resume
            existing_resume_upload.video_resume = video_resume if video_resume else existing_resume_upload.video_resume
            existing_resume_upload.save()  # Save the updated entry

            # Construct the full URLs for resume and video resume
            resume_url = self.get_full_url(existing_resume_upload.resume.url)
            video_resume_url = self.get_full_url(existing_resume_upload.video_resume.url) if video_resume else None

            return Response({
                "message": "Resume updated successfully.",
                "resume_code": existing_resume_upload.code,
                "resume_url": resume_url,
                "video_resume_url": video_resume_url,
            }, status=status.HTTP_200_OK)
        else:
            # If no existing resume, create a new one
            resume_code = self.generate_unique_code()

            resume_upload = ResumeUpload.objects.create(
                employee=user,
                resume=resume,
                video_resume=video_resume,
                code=resume_code
            )

            # Construct the full URLs for resume and video resume
            resume_url = self.get_full_url(resume_upload.resume.url)
            video_resume_url = self.get_full_url(resume_upload.video_resume.url) if video_resume else None

            return Response({
                "message": "Resume uploaded successfully.",
                "resume_code": resume_upload.code,
                "resume_url": resume_url,
                "video_resume_url": video_resume_url,
            }, status=status.HTTP_201_CREATED)

    def generate_unique_code(self):
        import random
        import string
        while True:
            # Generate a random code (adjust length as necessary)
            code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
            # Check if the code is unique
            if not ResumeUpload.objects.filter(code=code).exists():
                return code

    def get_full_url(self, file_path):
        # Assuming your API is accessible at http://127.0.0.1:8000/api/ or your domain
        # Add your base URL here, e.g., 'http://127.0.0.1:8000/api/'
        base_url = 'http://3.86.53.72:8000/api'
        return base_url + file_path + "?api=true"  # Append ?api=true to the URL


"""class AppliedJobsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee's code directly
        employee_code = self.request.user.code  # This should now be correctly populated by CustomJWTAuthentication

        # Filter JobApplications by `employee__code`
        applied_jobs = JobApplication.objects.filter(
            employee__code=employee_code,  # using employee's code directly
            applied_status=True
        ).values_list('job__code', flat=True)

        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=applied_jobs)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        if not queryset.exists():
            return Response({"detail": "No applied jobs found."}, status=404)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
"""
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Job, JobApplication
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Import the custom authentication

class AppliedJobsView(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication
    permission_classes = [permissions.IsAuthenticated]  # Ensure only authenticated users can access
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Get the authenticated user's code directly from the token
        employee_code = self.request.user.code  # This should be populated by CustomJWTAuthentication

        # Filter JobApplications by `employee__code`
        applied_jobs = JobApplication.objects.filter(
            employee__code=employee_code,  # Match employee's code
            applied_status=True  # Ensure the application is marked as applied
        ).values_list('job__code', flat=True)  # Get job codes

        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=applied_jobs)  # Get jobs that match the applied job codes

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        
        # If no jobs found, return a message
        if not queryset.exists():
            return Response({"detail": "No applied jobs found."}, status=404)

        # Serialize the queryset and return the list of jobs
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

"""class ShortlistedJobsView(generics.ListAPIView):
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
# ajapp/views.py"""
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Job, JobApplication
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Custom JWT authentication

class ShortlistedJobsView(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication
    permission_classes = [permissions.IsAuthenticated]  # Ensure only authenticated users can access
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee using the request.user object
        employee_code = self.request.user.code  # This should be populated by CustomJWTAuthentication
        
        # Filter JobApplications where shortlisted_status is True and employee matches
        shortlisted_jobs = JobApplication.objects.filter(
            employee__code=employee_code,  # Match employee's code
            shortlisted_status=True
        ).values_list('job__code', flat=True)  # Get job codes
        
        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=shortlisted_jobs)  # Get jobs that match the shortlisted job codes

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        
        # If no jobs found, return a message
        if not queryset.exists():
            return Response({"detail": "No shortlisted jobs found."}, status=404)
        
        # Serialize the queryset and return the list of jobs
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Job, JobApplication
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Custom JWT authentication

class OnboardedJobsView(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication
    permission_classes = [permissions.IsAuthenticated]  # Ensure only authenticated users can access
    serializer_class = JobSerializer  # Serializer for the Job model

    def get_queryset(self):
        # Fetch the authenticated employee using the request.user object
        employee_code = self.request.user.code  # This should be populated by CustomJWTAuthentication
        
        # Filter JobApplications where onboarded_status is True and employee matches
        onboarded_jobs = JobApplication.objects.filter(
            employee__code=employee_code,  # Match employee's code
            onboarded_status=True
        ).values_list('job__code', flat=True)  # Get job codes
        
        # Retrieve and return the Job objects corresponding to these applications
        return Job.objects.filter(code__in=onboarded_jobs)  # Get jobs that match the onboarded job codes

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        
        # If no jobs found, return a message
        if not queryset.exists():
            return Response({"detail": "No onboarded jobs found."}, status=404)
        
        # Serialize the queryset and return the list of jobs
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

class GetUserRoleView(APIView):
    permission_classes = [IsAuthenticated]  # Ensure the user is authenticated
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication

    def get(self, request):
        try:
            user = request.user  # This should already be populated by CustomJWTAuthentication
            if not user:
                raise AuthenticationFailed('User not found.')

            # Check the type of user
            if isinstance(user, Employer):
                role = 'Employer'
            elif isinstance(user, Employee):
                role = 'Employee'
            elif isinstance(user, Trainer):
                role = 'Trainer'
            elif isinstance(user, Volunteer):
                role = 'Volunteer'
            else:
                role = 'Unknown'

            return Response({'role': role}, status=200)

        except AuthenticationFailed:
            return Response({'detail': 'Authentication failed'}, status=401)
        except Exception as e:
            return Response({'detail': str(e)}, status=500)





class ApplyJobView(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [CustomJWTAuthentication]

    def post(self, request):
        user = request.user

        if not isinstance(user, Employee):
            return Response({"error": "Only employees can apply for jobs."}, status=status.HTTP_403_FORBIDDEN)

        job_code = request.data.get('job_code')
        if not job_code:
            return Response({"error": "Job code is required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            job = Job.objects.get(code=job_code)
        except Job.DoesNotExist:
            return Response({"error": "Job not found."}, status=status.HTTP_404_NOT_FOUND)

        # Check if the employee has already applied for this job
        existing_application = JobApplication.objects.filter(employee=user, job=job).first()
        if existing_application:
            return Response({"error": "You have already applied for this job."}, status=status.HTTP_400_BAD_REQUEST)

        # Generate a unique application code
        application_code = "AJA"+ self.generate_application_code()

        # Ensure the generated application code is unique
        while JobApplication.objects.filter(code=application_code).exists():
            application_code = self.generate_application_code()

        # Create the job application
        job_application = JobApplication.objects.create(
            job=job,
            employee=user,
            applied_status=True,
            code=application_code
        )

        # Return success response
        return Response({
            "message": "Job application submitted successfully.",
            "application_code": job_application.code,
            "job_title": job.job_title,
            "employee_name": f"{user.first_name} {user.last_name}",
        }, status=status.HTTP_201_CREATED)

    def generate_application_code(self):
        import random
        import string
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

"""
class JobApplicationsLists(APIView):
    def get(self, request, job_id):
        # Filter JobApplication by job_id (match it with job code)
        applications = JobApplication.objects.filter(job__code=job_id)

        # Check if any applications exist for the given job_id
        if not applications:
            return Response({"error": "No applications found for this job."}, status=status.HTTP_404_NOT_FOUND)

        # Prepare the list of application details to be returned
        applications_data = []
        for application in applications:
            applications_data.append({
                "application_code": application.code,
                "applied_status": application.applied_status,
                "shortlisted_status": application.shortlisted_status,
                "onboarded_status": application.onboarded_status,
                "employee_code": application.employee.code,  # Employee code for reference
                "employee_name": f"{application.employee.first_name} {application.employee.last_name}",  # Employee full name
                "job_title": application.job.job_title,  # Job title for reference
            })

        return Response({
            "job_id": job_id,  # Include the job_id in the response
            "applications": applications_data  # List of application data
        }, status=status.HTTP_200_OK)"""

from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.conf import settings
from ajapp.models import JobApplication, ResumeUpload

class JobApplicationsLists(APIView):
    def get(self, request, job_id):
        # Filter JobApplication by job_id (match it with job code)
        applications = JobApplication.objects.filter(job__code=job_id)

        # Check if any applications exist for the given job_id
        if not applications:
            return Response({"error": "No applications found for this job."}, status=status.HTTP_404_NOT_FOUND)

        # Prepare the list of application details to be returned
        applications_data = []
        for application in applications:
            # Get the resume and video resume for the employee
            try:
                resume_upload = ResumeUpload.objects.get(employee=application.employee)
                resume_url = self.get_full_url(resume_upload.resume.url) if resume_upload.resume else None
                video_resume_url = self.get_full_url(resume_upload.video_resume.url) if resume_upload.video_resume else None
            except ResumeUpload.DoesNotExist:
                resume_url = None
                video_resume_url = None

            applications_data.append({
                "application_code": application.code,
                "applied_status": application.applied_status,
                "shortlisted_status": application.shortlisted_status,
                "onboarded_status": application.onboarded_status,
                "employee_code": application.employee.code,  # Employee code for reference
                "employee_name": f"{application.employee.first_name} {application.employee.last_name}",  # Employee full name
                "job_title": application.job.job_title,  # Job title for reference
                "resume_url": f'{base_url}' + resume_url,  # Resume URL with full path
                "video_resume_url": f'{base_url}'+video_resume_url,  # Video resume URL with full path
            })

        # Return the list of application data with resumes
        return Response(applications_data, status=status.HTTP_200_OK)


    def get_full_url(self, relative_url):
        """
        Helper method to generate the full URL by prepending the domain and 'api/'.
        """
        return f"/api{relative_url}"  # Ensure 'SITE_URL' is set in your settings.py

class JobApplications_shortlisted_Lists(APIView):
    def get(self, request, job_id):
        # Filter JobApplication by job_id (match it with job code) and shortlisted_status=1
        applications = JobApplication.objects.filter(job__code=job_id, shortlisted_status=1)

        # Check if any applications exist for the given job_id and shortlisted status
        if not applications:
            return Response({"error": "No shortlisted applications found for this job."}, status=status.HTTP_404_NOT_FOUND)

        # Prepare the list of application details to be returned
        applications_data = []
        for application in applications:
            # Get the resume and video resume for the employee
            try:
                resume_upload = ResumeUpload.objects.get(employee=application.employee)
                resume_url = self.get_full_url(resume_upload.resume.url) if resume_upload.resume else None
                video_resume_url = self.get_full_url(resume_upload.video_resume.url) if resume_upload.video_resume else None
            except ResumeUpload.DoesNotExist:
                resume_url = None
                video_resume_url = None

            applications_data.append({
                "application_code": application.code,
                "applied_status": application.applied_status,
                "shortlisted_status": application.shortlisted_status,
                "onboarded_status": application.onboarded_status,
                "employee_code": application.employee.code,  # Employee code for reference
                "employee_name": f"{application.employee.first_name} {application.employee.last_name}",  # Employee full name
                "job_title": application.job.job_title,  # Job title for reference
                "resume_url": resume_url,  # Resume URL with full path
                "video_resume_url": video_resume_url,  # Video resume URL with full path
            })

        # Return the list of application data with resumes
        return Response(applications_data, status=status.HTTP_200_OK)
    
    def get_full_url(self, relative_url):
        """
        Helper method to generate the full URL by prepending the domain and 'api/'.
        """
        return f"/api{relative_url}"  # Ensure 'SITE_URL' is set in your settings.py
class JobApplications_onboarded_Lists(APIView):
    def get(self, request, job_id):
        # Filter JobApplication by job_id (match it with job code) and shortlisted_status=1
        applications = JobApplication.objects.filter(job__code=job_id, onboarded_status=1)

        # Check if any applications exist for the given job_id and shortlisted status
        if not applications:
            return Response({"error": "No shortlisted applications found for this job."}, status=status.HTTP_404_NOT_FOUND)

        # Prepare the list of application details to be returned
        applications_data = []
        for application in applications:
            # Get the resume and video resume for the employee
            try:
                resume_upload = ResumeUpload.objects.get(employee=application.employee)
                resume_url = self.get_full_url(resume_upload.resume.url) if resume_upload.resume else None
                video_resume_url = self.get_full_url(resume_upload.video_resume.url) if resume_upload.video_resume else None
            except ResumeUpload.DoesNotExist:
                resume_url = None
                video_resume_url = None

            applications_data.append({
                "application_code": application.code,
                "applied_status": application.applied_status,
                "shortlisted_status": application.shortlisted_status,
                "onboarded_status": application.onboarded_status,
                "employee_code": application.employee.code,  # Employee code for reference
                "employee_name": f"{application.employee.first_name} {application.employee.last_name}",  # Employee full name
                "job_title": application.job.job_title,  # Job title for reference
                "resume_url": resume_url,  # Resume URL with full path
                "video_resume_url": video_resume_url,  # Video resume URL with full path
            })

        # Return the list of application data with resumes
        return Response(applications_data, status=status.HTTP_200_OK)
    
    def get_full_url(self, relative_url):
        """
        Helper method to generate the full URL by prepending the domain and 'api/'.
        """
        return f"/api{relative_url}"  # Ensure 'SITE_URL' is set in your settings.py
class ShortlistJobApplicationView(APIView):
    def put(self, request, application_code):
        # Try to find the job application based on the code
        try:
            application = JobApplication.objects.get(code=application_code)
        except JobApplication.DoesNotExist:
            return Response({"error": "Application not found."}, status=status.HTTP_404_NOT_FOUND)

        # Get the activation status from the request data
        shortlisted_status = request.data.get("shortlisted_status")

        if shortlisted_status is None:
            return Response({"error": "shortlisted_status is required."}, status=status.HTTP_400_BAD_REQUEST)

        # Update the shortlisted_status
        application.shortlisted_status = shortlisted_status
        application.save()

        # If switching to True, send a congratulatory email
        if shortlisted_status:
            employee = application.employee
            company_name = application.job.company_name

            # Send a congratulatory email to the employee
            subject = "Congratulations! You have been shortlisted."
            message = f"Dear {employee.first_name} {employee.last_name},\n\n" \
                      f"Congratulations! You have been shortlisted for the position of {application.job.job_title}.\n\n" \
                      f"Your application code is: {application.code}\n\n" \
                      f"Company: {company_name}\n" \
                      f"Best regards,\nThe Team"
            from_email = settings.DEFAULT_FROM_EMAIL  # Or your sender email

            # Send the email
            send_mail(subject, message, from_email, [employee.email])

            response_message = "Application successfully shortlisted and email sent."
        else:
            response_message = "Shortlisted status set to False."

        return Response({
            "message": response_message,
            "application_code": application.code,
            "shortlisted_status": application.shortlisted_status
        }, status=status.HTTP_200_OK)

    
class OnboardJobApplicationView(APIView):
    def put(self, request, application_code):
        # Try to find the job application based on the code
        try:
            application = JobApplication.objects.get(code=application_code)
        except JobApplication.DoesNotExist:
            return Response({"error": "Application not found."}, status=status.HTTP_404_NOT_FOUND)

        # Check if already onboarded
        if application.onboarded_status:
            return Response({"message": "Already onboarded."}, status=status.HTTP_200_OK)

        # Update the onboarded_status to True
        application.onboarded_status = True
        application.save()

        # Get the employee associated with the job application
        employee = application.employee

        # Get the company details from the job model
        company_name = application.job.company_name
        

        # Send a congratulatory email to the employee
        subject = "Congratulations! You have been onboarded."
        message = f"Dear {employee.first_name} {employee.last_name},\n\n" \
                  f"Congratulations! You have been successfully onboarded for the position of {application.job.job_title}.\n\n" \
                  f"Your application code is: {application.code}\n\n" \
                  f"Company: {company_name}\n" \
                  f"Best regards,\nThe Team"
        from_email = settings.DEFAULT_FROM_EMAIL  # Or your sender email

        # Send the email
        send_mail(subject, message, from_email, [employee.email])

        return Response({
            "message": "Application successfully onboarded and email sent.",
            "application_code": application.code,
            "onboarded_status": application.onboarded_status
        }, status=status.HTTP_200_OK)
 # Assuming Employer model is correctly defined

"""class CreateJobView(APIView):
    def post(self, request):
        # Extract the token from the Authorization header
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            raise AuthenticationFailed('Authorization header is missing')

        try:
            # Get the token part after 'Bearer'
            token = auth_header.split(' ')[1]
            payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=['HS256'])
            
            # Extract the user_id from the decoded token (this is the employer's code)
            user_id = payload.get('user_id')  # user_id is the 'code' for Employer model
            if not user_id:
                raise AuthenticationFailed('User ID missing in token')

        except (jwt.ExpiredSignatureError, jwt.DecodeError, IndexError):
            raise AuthenticationFailed('Invalid or expired token')

        # Create the job using the provided job data
        job_data = request.data
        job = Job.objects.create(
            job_title=job_data.get('job_title'),
            company_name=job_data.get('company_name'),
            employment_type=job_data.get('employment_type'),
            skills=job_data.get('skills'),
            code=job_data.get('code'),
            department=job_data.get('department'),
            industry=job_data.get('industry'),
            work_mode=job_data.get('work_mode'),
            state=job_data.get('state'),
            location=job_data.get('location'),
            description=job_data.get('description'),
            salary_offered=job_data.get('salary_offered'),
            disability_eligible=job_data.get('disability_eligible'),
            experience_required=job_data.get('experience_required'),
            company_website=job_data.get('company_website'),
            number_of_positions=job_data.get('number_of_positions'),
            notice_period=job_data.get('notice_period'),
            activation_status=job_data.get('activation_status', True),  # Default True if not provided
            posted_by=user_id  # **Correctly assigning to the 'posted_by' field (employer's code)**
        )

        return Response({"message": "Job created successfully!", "job_id": job.id}, status=status.HTTP_201_CREATED)
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Job
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Custom JWT authentication
"""
class JobCreateView(generics.CreateAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Use your custom JWT authentication
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer

    def post(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # Authenticated user from the JWT token
        user_code = user.code  # Use `user.code` as `user_id`

        # Add `posted_by` to request data
        job_data = request.data.copy()
        job_data['posted_by'] = user_code

        # Serialize and save the job data
        serializer = self.get_serializer(data=job_data)
        serializer.is_valid(raise_exception=True)
        job = serializer.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Job
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Custom JWT authentication

class JobCreateView(generics.CreateAPIView):
    authentication_classes = [CustomJWTAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer

    def post(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # This gets the authenticated user object from the token
        print(f"Authenticated user: {user}")  # Debugging line

        if user:
            user_code = user.code  # Use `user.code` as the `user_id` from the token
            print(f"User code from token: {user_code}")  # Debugging line

            # Add `posted_by` to request data
            job_data = request.data.copy()
            job_data['posted_by'] = user_code  # Set posted_by to the user code

            print(f"Job data before saving: {job_data}")  # Debugging line

            # Serialize and save the job data
            serializer = self.get_serializer(data=job_data)
            if serializer.is_valid():  # Check if the serializer data is valid
                job = serializer.save()  # Save the job
                print(f"Job saved: {job}")  # Debugging line

                # Return the serialized data as a response
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                print(f"Serializer errors: {serializer.errors}")  # Debugging line for validation errors
                return Response({"error": "Invalid job data."}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({"error": "User not authenticated."}, status=status.HTTP_401_UNAUTHORIZED)
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Job
from .serializers import JobSerializer
from .authentication import CustomJWTAuthentication  # Import your custom authentication class

class JobListView(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Use your custom JWT authentication
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer

    def get(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # This gets the authenticated user object from the token
        
        if user:
            user_code = user.code  # Use `user.code` as the `user_id` from the token
            
            # Fetch all jobs where `posted_by` matches the user code
            jobs = Job.objects.filter(posted_by=user_code)
            
            # Serialize the job data
            serializer = JobSerializer(jobs, many=True)
            
            # Return the serialized job data as a response
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response({"error": "User not authenticated."}, status=status.HTTP_401_UNAUTHORIZED)
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Job

class DeactivateJobView(generics.UpdateAPIView):
    queryset = Job.objects.all()  # This will work with all Job instances
    permission_classes = []  # No authentication or permission classes required
    authentication_classes = []  # No authentication class

    lookup_field = 'code'  # Use 'code' as the lookup field

    def update(self, request, *args, **kwargs):
        job_code = kwargs.get('code')  # Retrieve the 'code' from URL

        try:
            job = self.get_object()  # Fetch the job using the 'code' field
        except Job.DoesNotExist:
            return Response({'error': f'Job with code {job_code} not found.'}, status=status.HTTP_404_NOT_FOUND)

        # Toggle the activation_status
        job.activation_status = not job.activation_status  # Invert the current status
        job.save()

        # Return the updated activation status in the response
        return Response({'detail': f'Job with code {job_code} activation status toggled successfully.',
                         'activation_status': job.activation_status}, status=status.HTTP_200_OK)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from ajapp.models import Employer, Employee, Trainer, Volunteer
from rest_framework import status
from .authentication import CustomJWTAuthentication  # Ensure that you are importing your custom authentication

class UserProfileView(APIView):
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication
    permission_classes = [IsAuthenticated]  # Ensure only authenticated users can access

    def get(self, request):
        """
        Retrieve the profile of the authenticated user based on the JWT token.
        """
        user = request.user  # Get the authenticated user from the request
        user_profile = UserProfile.objects.filter(user_code=user.code).first()

        # Check if user is of type Employer
        if isinstance(user, Employer):
            user_type = 'Employer'
            profile_data = {
                "id": user.code,
                "email": user.email,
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
                "company_logo": f'{base_url}' + user.company_logo.url if user.company_logo else None,
                "gst_file": f'{base_url}' + user.gst_file.url if user.gst_file else None,
                "pan": f'{base_url}'+ user.pan.url if user.pan else None,
                "registration_certificate": f'{base_url}'+ user.registration_certificate.url if user.registration_certificate else None,
                "head_first_name": user.head_first_name,
                "head_last_name": user.head_last_name,
                "head_email": user.head_email,
                "head_contact": user.head_contact,
                "head_designation": user.head_designation,
                "user_role": user.user_role,
                "last_login": user.last_login,
                "profile_image": f'{base_url}' + user_profile.profile_image.url if user_profile and user_profile.profile_image else None  # Add profile image
            
            }
        # Check if user is of type Employee
        elif isinstance(user, Employee):
            user_type = 'Employee'
            profile_data = {
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "country": user.country,
                "state": user.state,
                "address": user.address,
                "profile_image": f'{base_url}' + user_profile.profile_image.url if user_profile and user_profile.profile_image else None,
                "skills": user.skills,
                "user_role": user.user_role,
                "disability": user.disability,
                "disability_certificate": f'{base_url}' + user.disability_certificate.url if user.disability_certificate else None,
                "availability_of_work": user.availability_of_work,
                "languages_known": user.languages_known,
                "willing_to_relocate": user.willing_to_relocate,
                "last_login": user.last_login,
            }
            profile_data['job_experiences'] = [{
                "job_role": exp.job_role,
                "employment_type": exp.employment_type,
                "company_name": exp.company_name,
                "start_date": exp.start_date,
                "end_date": exp.end_date,
                "location": exp.location,
                "location_type": exp.location_type,
                "work_description": exp.work_description,
            } for exp in user.job_experiences.all()]

            profile_data['educations'] = [{
                "degree_level": edu.degree_level,
                "college": edu.college,
                "field_of_study": edu.field_of_study,
                "start_date": edu.start_date,
                "end_date": edu.end_date,
                "percentage": edu.percentage,
                "description": edu.description,
            } for edu in user.educations.all()]

            profile_data['projects'] = [{
                "project_title": proj.project_title,
                "project_status": proj.project_status,
                "project_description": proj.project_description,
                "start_date": proj.start_date,
                "end_date": proj.end_date,
            } for proj in user.projects.all()]
        
        # Check if user is of type Trainer
        elif isinstance(user, Trainer):
            user_type = 'Trainer'
            profile_data = {
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "user_role": user.user_role,
                "address": user.address,
                "profile_image": f'{base_url}' + user_profile.profile_image.url if user_profile and user_profile.profile_image else None,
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
            }

        # Check if user is of type Volunteer
        elif isinstance(user, Volunteer):
            user_type = 'Volunteer'
            profile_data = {
                "first_name": user.first_name,
                "last_name": user.last_name,
                "mobile_number": user.mobile_number,
                "state": user.state,
                "address": user.address,
                "no_of_hours": user.no_of_hours,
                "profile_image": f'{base_url}' + user_profile.profile_image.url if user_profile and user_profile.profile_image else None,
                "purpose": user.purpose,
                "user_role": user.user_role,
                "availability_of_work": user.availability_of_work,
                "verification_token": str(user.verification_token),
                "code": user.code,
                "last_login": user.last_login,
            }

        else:
            return Response({"error": "User type not recognized."}, status=status.HTTP_400_BAD_REQUEST)

        # Return the profile data as a response
        return Response({"user_type": user_type, "user_profile": profile_data}, status=status.HTTP_200_OK)
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .serializers import EmployerSerializer, EmployeeSerializer, TrainerSerializer, VolunteerSerializer
from .models import Employer, Employee, Trainer, Volunteer

class UserProfileUpdateView(APIView):
    authentication_classes = [CustomJWTAuthentication]  # Use custom JWT authentication
    permission_classes = [IsAuthenticated]  # Ensure only authenticated users can access

    def patch(self, request):
        """
        Update the profile of the authenticated user.
        """
        user = request.user  # Get the authenticated user from the request

        # Check user type and select the correct serializer
        if isinstance(user, Employer):
            serializer = EmployerSerializer(user, data=request.data, partial=True)  # partial=True to allow partial updates
        elif isinstance(user, Employee):
            serializer = EmployeeSerializer(user, data=request.data, partial=True)
        elif isinstance(user, Trainer):
            serializer = TrainerSerializer(user, data=request.data, partial=True)
        elif isinstance(user, Volunteer):
            serializer = VolunteerSerializer(user, data=request.data, partial=True)
        else:
            return Response({"error": "User type not recognized."}, status=status.HTTP_400_BAD_REQUEST)

        # Validate and save the updated data
        if serializer.is_valid():
            serializer.save()  # Save the updated user data
            return Response({"message": "Profile updated successfully", "user_profile": serializer.data}, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework.permissions import IsAuthenticated
from ajapp.models import Employer, Employee, Trainer, Volunteer
from .models import UserProfile
from .authentication import CustomJWTAuthentication

class ProfileImageUploadView(APIView):
    authentication_classes = [CustomJWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Upload a profile image for the authenticated user.
        """
        user = request.user
        token = request.headers.get('Authorization').split(' ')[1]

        try:
            # Decode the token to get user details
            access_token = AccessToken(token)
            user_type = access_token.get('user_type')
            user_id = access_token.get('user_id')

            # Fetch the user based on the token
            if user_type == 'Employer':
                user = Employer.objects.filter(code=user_id).first()
            elif user_type == 'Employee':
                user = Employee.objects.filter(code=user_id).first()
            elif user_type == 'Trainer':
                user = Trainer.objects.filter(code=user_id).first()
            elif user_type == 'Volunteer':
                user = Volunteer.objects.filter(code=user_id).first()

            if not user:
                return Response({"error": "User not found."}, status=status.HTTP_404_NOT_FOUND)

            # Check if an image is provided in the request data
            if 'image' not in request.FILES:
                return Response({"error": "No image provided."}, status=status.HTTP_400_BAD_REQUEST)

            image = request.FILES['image']
            
            # Create or update the user profile image
            user_profile, created = UserProfile.objects.update_or_create(
                user_code=user.code, 
                user_type=user_type,
                defaults={'profile_image': image}
            )

            return Response({
                "message": "Profile image uploaded successfully.",
                "profile_image_url":f'{base_url}'+ user_profile.profile_image.url
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Admin  # Replace with the correct import path
from .serializers import AdminSerializer  # Replace with the correct import path

class AdminCreateView(APIView):
    def post(self, request):
        serializer = AdminSerializer(data=request.data)
        if serializer.is_valid():
            admin = serializer.save()
            return Response({
                "message": "Admin created successfully",
                "admin_id": admin.id,
                "email": admin.email
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import Employer, Employee, Trainer, Volunteer  # Adjust import paths
from .serializers import (
    EmployerSerializer, EmployeeSerializer, TrainerSerializer, VolunteerSerializer,
)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Employer
from .serializers import EmployerSerializer
from django.http import JsonResponse

class EmployerListView(APIView):

    def get(self, request):
        employers = Employer.objects.all()
        base_url = request.build_absolute_uri('/')[:-1]  # Get the base URL

        employer_data = []
        for employer in employers:
            
            employer_data.append({
                "company_name": employer.company_name,
                "company_contact": employer.company_contact,
                "email": employer.email,
                "company_website": employer.company_website,
                "industry": employer.industry,
                "location": employer.location,
                "fblink": employer.fblink,
                "instalink": employer.instalink,
                "linkedinlink": employer.linkedinlink,
                "xlink": employer.xlink,
                "company_logo": f"{base_url}{employer.company_logo.url}" if employer.company_logo else None,
                "gst_file": f"{base_url}{employer.gst_file.url}" if employer.gst_file else None,
                "pan": f"{base_url}{employer.pan.url}" if employer.pan else None,
                "registration_certificate": f"{base_url}{employer.registration_certificate.url}" if employer.registration_certificate else None,
                "head_first_name": employer.head_first_name,
                "head_last_name": employer.head_last_name,
                "head_email": employer.head_email,
                "head_contact": employer.head_contact,
                "head_designation": employer.head_designation,
                "company_size": employer.company_size,
                "code": employer.code,  # Assuming the `code` field exists in your model
            })

        return JsonResponse(employer_data, safe=False, status=200)



class EmployeeListView(APIView):
    
    def get(self, request):
        employees = Employee.objects.all()
        base_url = request.build_absolute_uri('/')[:-1]  # Get the base URL

        # Serialize the employee data
        serializer = EmployeeSerializer(employees, many=True, context={'request': request})
        employee_data = serializer.data

        # Add resume and video_resume URLs to employee data
        for employee in employee_data:
            employee_code = employee.get('code')  # Assuming 'code' exists in serialized data
            if employee_code:
                try:
                    # Find the matched employee by code
                    matched_employee = Employee.objects.get(code=employee_code)

                    # Add employee ID to the response
                    employee['id'] = f"{matched_employee.id}"
                    print(matched_employee.id)

                    # Fetch the associated resume for the matched employee
                    try:
                        resume_upload = ResumeUpload.objects.get(employee=matched_employee.id)
                        employee['resume'] = f"{base_url}{resume_upload.resume.url}" if resume_upload.resume else None
                        employee['video_resume'] = f"{base_url}{resume_upload.video_resume.url}" if resume_upload.video_resume else None
                    except ResumeUpload.DoesNotExist:
                        employee['resume'] = None
                        employee['video_resume'] = None

                except Employee.DoesNotExist:
                    employee['id'] = "Unknown"  # Fallback in case no match is found
                    employee['resume'] = None
                    employee['video_resume'] = None
            else:
                employee['id'] = "No Code Provided"
                employee['resume'] = None
                employee['video_resume'] = None

        return Response(employee_data, status=status.HTTP_200_OK)



class TrainerListView(APIView):
    
    def get(self, request):
        trainers = Trainer.objects.all()
        base_url = request.build_absolute_uri('/')[:-1]  # Get the base URL

        # Serialize the data
        serializer = TrainerSerializer(trainers, many=True, context={'request': request})
        trainer_data = serializer.data

        # Add base URL to media fields
        for trainer in trainer_data:
            if trainer.get('aadhaar_card'):
                trainer['aadhaar_card'] = {trainer['aadhaar_card']}
            if trainer.get('pan_card'):
                trainer['pan_card'] = trainer['pan_card']
            if trainer.get('resume'):
                trainer['resume'] = str(trainer['resume'])

        return Response(trainer_data, status=status.HTTP_200_OK)
class VolunteerListView(APIView):
    
    def get(self, request):
        volunteers = Volunteer.objects.all()
        base_url = request.build_absolute_uri('/')[:-1]  # Get the base URL

        # Serialize the data
        serializer = VolunteerSerializer(volunteers, many=True, context={'request': request})
        volunteer_data = serializer.data

        # Add base URL to media fields
        for volunteer in volunteer_data:
            if volunteer.get('aadhaar_card'):
                volunteer['aadhaar_card'] = f"{base_url}{volunteer['aadhaar_card']}"
            if volunteer.get('pan_card'):
                volunteer['pan_card'] = f"{base_url}{volunteer['pan_card']}"
            if volunteer.get('resume'):
                volunteer['resume'] = f"{base_url}{volunteer['resume']}"

        return Response(volunteer_data, status=status.HTTP_200_OK)

from django.db.models import Q

class jobs_short(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Custom JWT authentication
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer

    def get(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # This gets the authenticated user object from the token

        if user:
            user_code = user.code  # Use `user.code` as the `posted_by` value
            
            # Filter jobs posted by the user and with at least one shortlisted application
            jobs = Job.objects.filter(
                posted_by=user_code,
                jobapplication__shortlisted_status=True  # Matches shortlisted applications
            ).distinct()  # Ensures unique results

            # Serialize the filtered job data
            serializer = JobSerializer(jobs, many=True)
            
            # Return the serialized job data as a response
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response({"error": "User not authenticated."}, status=status.HTTP_401_UNAUTHORIZED)
from django.db.models import Q

class jobs_on(generics.ListAPIView):
    authentication_classes = [CustomJWTAuthentication]  # Custom JWT authentication
    permission_classes = [IsAuthenticated]
    serializer_class = JobSerializer

    def get(self, request, *args, **kwargs):
        # Retrieve the user from the token
        user = request.user  # This gets the authenticated user object from the token

        if user:
            user_code = user.code  # Use `user.code` as the `posted_by` value
            
            # Filter jobs posted by the user and with at least one shortlisted application
            jobs = Job.objects.filter(
                posted_by=user_code,
                jobapplication__onboarded_status=True  # Matches shortlisted applications
            ).distinct()  # Ensures unique results

            # Serialize the filtered job data
            serializer = JobSerializer(jobs, many=True)
            
            # Return the serialized job data as a response
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response({"error": "User not authenticated."}, status=status.HTTP_401_UNAUTHORIZED)

from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework import status

from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.parsers import JSONParser
from rest_framework import status

class AemployerJobsView(APIView):
    def post(self, request):
        # Parse the JSON body
        try:
            data = JSONParser().parse(request)
            code = data.get('code')
        except Exception as e:
            return JsonResponse(
                {"error": "Invalid JSON data."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not code:
            return JsonResponse(
                {"error": "The 'code' field is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Check if the employer exists with the provided code
        try:
            employer = Employer.objects.get(code=code)
        except Employer.DoesNotExist:
            return JsonResponse(
                {"error": "Employer with the given code does not exist."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Fetch jobs posted by the employer
        jobs = Job.objects.filter(posted_by=employer.code)
        if not jobs.exists():
            return JsonResponse(
                {"message": "No jobs posted by this employer."},
                status=status.HTTP_200_OK
            )

        base_url = request.build_absolute_uri('/')[:-1]  # Get the base URL
        jobs_data = []

        for job in jobs:
            jobs_data.append({
                "job_title": job.job_title,
                "company_name": job.company_name,
                "employment_type": job.employment_type,
                "skills": job.skills,
                "code": job.code,
                "department": job.department,
                "qualification_required": job.qualification_required,
                "industry": job.industry,
                "work_mode": job.work_mode,
                "state": job.state,
                "location": job.location,
                "description": job.description,
                "salary_offered": str(job.salary_offered),
                "disability_eligible": job.disability_eligible,
                "experience_required": job.experience_required,
                "company_website": job.company_website,
                "number_of_positions": job.number_of_positions,
                "notice_period": job.notice_period,
                "activation_status": job.activation_status,
                "posted_by": job.posted_by,
                "posted_date":job.posted_date
            })

        return JsonResponse(jobs_data, safe=False, status=status.HTTP_200_OK)
