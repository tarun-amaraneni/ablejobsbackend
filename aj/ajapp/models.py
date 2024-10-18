from django.db import models
import uuid
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# Custom User Manager
class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


# Employer Model
"""class Employer(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    company_name = models.CharField(max_length=255)
    company_contact = models.CharField(max_length=10)
    code = models.CharField(max_length=10, unique=True, blank=True)
    company_size = models.CharField(max_length=255)
    head_first_name = models.CharField(max_length=255)
    head_last_name = models.CharField(max_length=255)
    head_email = models.EmailField(unique=True)
    head_contact = models.CharField(max_length=10)
    job_role = models.CharField(max_length=255, default='Employer')
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False)
    token_created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'  # Setting the unique identifier as email
    REQUIRED_FIELDS = ['company_name']

    # Custom related_name to avoid clashes
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='employer_user_set',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='employer_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )

    objects = CustomUserManager()

    def __str__(self):
        return self.email"""
# Updated Employer Model
class Employer(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    company_name = models.CharField(max_length=255)
    company_contact = models.CharField(max_length=10)
    code = models.CharField(max_length=10, unique=True, blank=True)
    company_size = models.CharField(max_length=255)
    head_first_name = models.CharField(max_length=255)
    head_last_name = models.CharField(max_length=255)
    head_email = models.EmailField(unique=True)
    head_contact = models.CharField(max_length=10)
    job_role = models.CharField(max_length=255, default='Employer')
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False)
    token_created_at = models.DateTimeField(auto_now_add=True)
    company_website = models.URLField(max_length=255, blank=True)
    industry = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    size_of_company = models.CharField(max_length=255, blank=True)
    fblink = models.URLField(max_length=255, blank=True)
    instalink = models.URLField(max_length=255, blank=True)
    linkedinlink = models.URLField(max_length=255, blank=True)
    xlink = models.URLField(max_length=255, blank=True)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    gst_file = models.FileField(upload_to='documents/gst/', blank=True, null=True)
    pan = models.FileField(upload_to='documents/pan/', blank=True, null=True)
    registration_certificate = models.FileField(upload_to='documents/certificates/', blank=True, null=True)
    head_designation = models.CharField(max_length=255, blank=True)

    USERNAME_FIELD = 'email'  # Setting the unique identifier as email
    REQUIRED_FIELDS = ['company_name']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='employer_user_set',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='employer_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )

    objects = CustomUserManager()

    def __str__(self):
        return self.email


# Employee Model
class Employee(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.TextField()
    code = models.CharField(max_length=10, unique=True, blank=True)
    job_role = models.CharField(max_length=255, default='Employee')
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    # Custom related_name to avoid clashes
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='employee_user_set',
        blank=True,
        help_text='The groups this user belongs to.'
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='employee_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.'
    )

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# Job Model
class Job(models.Model):
    company_name = models.CharField(max_length=255)
    job_role = models.CharField(max_length=255)
    job_type = models.CharField(max_length=100)  # e.g., Full-time, Part-time, Contract
    experience_years = models.IntegerField()
    experience_months = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    required_technology_stack = models.TextField()
    location = models.CharField(max_length=255)
    job_description = models.TextField()
    notice_period = models.CharField(max_length=100)  # e.g., Immediate, 30 days
    posted_by = models.ForeignKey(Employer, to_field='code', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.job_role} at {self.company_name}"


# Class Model
class Class(models.Model):
    class_name = models.CharField(max_length=255)
    posted_by_employer = models.ForeignKey(Employer, null=True, blank=True, on_delete=models.CASCADE)
    posted_by_employee = models.ForeignKey(Employee, null=True, blank=True, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.class_name
