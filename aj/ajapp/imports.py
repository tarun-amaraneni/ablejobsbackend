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
from rest_framework.response import Response
from rest_framework import status
from .models import Employer, Job
from .serializers import JobSerializer
from rest_framework.views import APIView


from rest_framework import generics, status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.utils import timezone
from django.urls import reverse
import uuid
from .models import Employer, Employee, Trainer, Volunteer 
from rest_framework import generics, status
from rest_framework.response import Response
from django.utils import timezone
from .models import Employer, Employee, Trainer, Volunteer  # Import your models
from django.contrib.auth.hashers import make_password
from .serializers import ResetPasswordSerializer
from datetime import timedelta
import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Job
from .serializers import JobListSerializer  # Use the renamed JobListSerializer
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from .models import Job
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Job
from .serializers import JobSerializer
from rest_framework import generics
from .models import Job
from .serializers import JobSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Job, JobApplication, Employee

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Job, JobApplication, Employee

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Employee, Job, JobApplication
from .serializers import JobApplicationSerializer
import logging
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken
from django.shortcuts import get_object_or_404
from ajapp.models import Employee, Job, JobApplication
from ajapp.serializers import JobApplicationSerializer
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import JobApplication, Job
from .serializers import EmployeeSerializer  # You need to create this serializer

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import JobApplication, Employee
from .serializers import EmployeeSerializer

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

from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework import generics
import logging

logger = logging.getLogger(__name__)
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ResumeUpload, Employee
from .serializers import ResumeUploadSerializer 
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details

from rest_framework import permissions, generics
from rest_framework.response import Response
from ajapp.models import Job, JobApplication
from ajapp.serializers import JobSerializer
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import JobApplication, Job, Employee
from .serializers import JobSerializer  # Assuming you have a JobSerializer to serialize Job details

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from ajapp.authentication import CustomJWTAuthentication  # Import the custom authentication class
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.exceptions import AuthenticationFailed

from rest_framework.exceptions import AuthenticationFailed
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from .models import JobApplication, Job, Employee
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import JobApplication
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings
from .models import JobApplication
    
from rest_framework import serializers, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from ajapp.models import Job, Employer
from rest_framework.exceptions import AuthenticationFailed
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Job, Employer
from .serializers import JobSerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from ajapp.models import Job
from ajapp.authentication import CustomJWTAuthentication  # Assuming your custom JWT authentication

import jwt
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Job, Employer
from rest_framework import status
from django.conf import settings
import jwt
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import AuthenticationFailed
from django.conf import settings
from .models import Job, Employer 