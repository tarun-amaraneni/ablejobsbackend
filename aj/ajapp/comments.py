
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

"""class JobCreateView(generics.CreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

    def perform_create(self, serializer):
        employer = self.request.user
        if isinstance(employer, Employer):
            job_instance = serializer.save(posted_by=employer)
            return Response(JobSerializer(job_instance).data, status=status.HTTP_201_CREATED)
        else:
            return Response({"error": "Invalid employer."}, status=status.HTTP_403_FORBIDDEN)"""

"""class ApplyJobView(generics.CreateAPIView):
    serializer_class = JobApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request, *args, **kwargs):
        # Log user information for debugging
        logger.debug(f"Authenticated User: {request.user}, Email: {getattr(request.user, 'email', 'No email')}")
        logger.debug(f"Authorization Header: {request.headers.get('Authorization')}")
        logger.debug(f"Authenticated User: {request.user}, Is Authenticated: {request.user.is_authenticated}")

        # Check if the authenticated user is in the Employee model
        try:
            employee = Employee.objects.get(email=request.user.email)  # Use email for lookup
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
        return Response(serializer.data, status=status.HTTP_201_CREATED)"""

"""class ApplyJobView(generics.CreateAPIView):
    serializer_class = JobApplicationSerializer

    def post(self, request, *args, **kwargs):
        # Extract token from the Authorization header
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return Response({'detail': 'Authentication credentials were not provided.'}, status=status.HTTP_401_UNAUTHORIZED)

        # Parse the token and check user type
        token_str = auth_header.split(' ')[1]
        try:
            # Decode the token to get user information
            token = AccessToken(token_str)
            user_id = token.get('user_id')
            user_type = token.get('user_type', None)
            
            # Check if the token user is of type Employee
            if user_type != 'Employee':
                return Response(
                    {'detail': 'Only employees are allowed to apply for jobs.', 'code': 'user_not_found'},
                    status=status.HTTP_403_FORBIDDEN
                )

            # Verify the user exists in Employee model
            try:
                employee = Employee.objects.get(id=user_id)
            except Employee.DoesNotExist:
                return Response(
                    {'detail': 'Employee not found.', 'code': 'user_not_found'},
                    status=status.HTTP_403_FORBIDDEN
                )

        except Exception as e:
            logger.error(f"Token validation error: {str(e)}")
            return Response({'detail': 'Invalid token.'}, status=status.HTTP_401_UNAUTHORIZED)

        # Proceed with job application for verified Employee users
        job_code = request.data.get('job_code')
        if not job_code:
            return Response({'detail': 'Job code is required.'}, status=status.HTTP_400_BAD_REQUEST)

        # Retrieve the job by code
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

"""
"""class ApplyJobView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    

    def post(self, request):
        # Get token from the Authorization header
        auth_header = request.headers.get('Authorization')

        # Debugging: Check if the token is being passed
        print(f"Authorization Header: {auth_header}")

        if not auth_header:
            raise AuthenticationFailed('Authorization header missing.')

        try:
            # Extract token and decode
            token = auth_header.split(' ')[1]  # Bearer <token>
            access_token = AccessToken(token)
            
            # Debugging: print out token contents for analysis
            print("Decoded Token:", access_token)

            user_type = access_token.get('user_type')  # Get user type from the token
            user_id = access_token.get('user_id')  # Get user ID from the token

            # Ensure user type is 'Employee'
            if user_type != 'Employee':
                raise AuthenticationFailed('User is not an employee.')

            # Validate if the employee exists
            try:
                employee = Employee.objects.get(id=user_id)
            except Employee.DoesNotExist:
                raise AuthenticationFailed('Employee not found with the provided token.')

        except Exception as e:
            # Log the error for debugging
            print(f"Error decoding token or finding user: {str(e)}")
            raise AuthenticationFailed(f'Error validating token: {str(e)}')

        # Extract the job code from the request data
        job_code = request.data.get('job_code')
        if not job_code:
            return Response({"error": "Job code is required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Find the job by code
            job = Job.objects.get(code=job_code)
        except Job.DoesNotExist:
            return Response({"error": "Job not found."}, status=status.HTTP_404_NOT_FOUND)

        # Check if the employee has already applied for this job
        existing_application = JobApplication.objects.filter(employee=employee, job=job).first()
        if existing_application:
            return Response({"error": "You have already applied for this job."}, status=status.HTTP_400_BAD_REQUEST)

        # Create a new job application
        job_application = JobApplication.objects.create(
            job=job,
            employee=employee,
            applied_status=True,
            code=self.generate_application_code()  # Generate a unique code for the application
        )

        # Return a success response with application details
        return Response({
            "message": "Job application submitted successfully.",
            "application_code": job_application.code,
            "job_title": job.job_title,
            "employee_name": f"{employee.first_name} {employee.last_name}",
        }, status=status.HTTP_201_CREATED)
    
    def generate_application_code(self):
        # This method will generate a unique code for the job application (e.g., a random 10-character string)
        import random
        import string
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
"""