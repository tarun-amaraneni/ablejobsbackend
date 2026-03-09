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
    user_role = models.CharField(max_length=255, default='Employer')
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False)
    token_created_at = models.DateTimeField(auto_now_add=True)
    company_website = models.URLField(max_length=255, blank=True)
    industry = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    fblink = models.URLField(max_length=255, blank=True)
    instalink = models.URLField(max_length=255, blank=True)
    linkedinlink = models.URLField(max_length=255, blank=True)
    xlink = models.URLField(max_length=255, blank=True)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    gst_file = models.FileField(upload_to='documents/gst/', blank=True, null=True)
    pan = models.FileField(upload_to='documents/pan/', blank=True, null=True)
    registration_certificate = models.FileField(upload_to='documents/certificates/', blank=True, null=True)
    head_designation = models.CharField(max_length=255, blank=True)
    last_login = models.DateTimeField(auto_now=True, null=True)
    profile_image = models.ImageField(upload_to='employer_profiles/', blank=True, null=True)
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

"""class Employee(AbstractBaseUser, PermissionsMixin):
    # Existing fields
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.TextField()
    code = models.CharField(max_length=10, unique=True, blank=True)
    # Educational Information
    college = models.CharField(max_length=255, blank=True, null=True)
    degree = models.CharField(max_length=255, blank=True, null=True)
    field_of_study = models.CharField(max_length=255, blank=True, null=True)
    startdate = models.DateField(blank=True, null=True)
    enddate = models.DateField(blank=True, null=True)
    grade = models.CharField(max_length=10, blank=True, null=True)
    activities = models.CharField(max_length=500, blank=True, null=True)
    education_description = models.TextField(max_length=1000, blank=True, null=True)

    # Work Information
    jobrole = models.CharField(max_length=255, default='Employee')
    employment_type = models.CharField(max_length=100, blank=True, null=True)
    companyname = models.CharField(max_length=255, blank=True, null=True)
    job_startdate = models.DateField(blank=True, null=True)
    job_enddate = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    location_type = models.CharField(max_length=100, blank=True, null=True)
    work_description = models.TextField(max_length=1000, blank=True, null=True)

    # Skills
    skills = models.TextField(blank=True, null=True)

    # Projects
    projecttitle = models.CharField(max_length=255, blank=True, null=True)
    projectstatus = models.CharField(max_length=100, blank=True, null=True)
    details_of_project = models.TextField(blank=True, null=True)

    # Disability Information
    disability = models.CharField(max_length=255, blank=True, null=True)
   
    disability_certificate = models.FileField(upload_to='disability_certificates/', blank=True, null=True)

    # Work Availability
    availability_of_work = models.CharField(max_length=255, blank=True, null=True)

    # Languages Known
    languages_known = models.CharField(max_length=255, blank=True, null=True)

    # Relocation
    willing_to_relocate = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)
    # Existing Fields...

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
"""
from django.db import models
import uuid
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin

"""
class JobExperience(models.Model):
    employee_code = models.CharField(max_length=10)  # Use employee code for mapping
    job_role = models.CharField(max_length=255)
    employment_type = models.CharField(max_length=100, blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    location_type = models.CharField(max_length=100, blank=True, null=True)
    work_description = models.TextField(blank=True, null=True)

class Education(models.Model):
    employee_code = models.CharField(max_length=10)  # Use employee code for mapping
    degree_level = models.CharField(max_length=100)  # e.g., SSC, Intermediate, UG, PG, PhD
    college = models.CharField(max_length=255, blank=True, null=True)
    field_of_study = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

class Employee(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.TextField()
    projecttitle = models.CharField(max_length=255, blank=True, null=True)
    projectstatus = models.CharField(max_length=100, blank=True, null=True)
    details_of_project = models.TextField(blank=True, null=True)

    code = models.CharField(max_length=10, unique=True, blank=True)  # Code field for mapping
    skills = models.TextField(blank=True, null=True)
    disability = models.CharField(max_length=255, blank=True, null=True)
    disability_certificate = models.FileField(upload_to='disability_certificates/', blank=True, null=True)
    availability_of_work = models.CharField(max_length=255, blank=True, null=True)
    languages_known = models.CharField(max_length=255, blank=True, null=True)
    willing_to_relocate = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='employee_user_set',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='employee_user_permissions',
        blank=True,
    )

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"""


class Employee(AbstractBaseUser, PermissionsMixin):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.TextField()
    projecttitle = models.CharField(max_length=255, blank=True, null=True)
    projectstatus = models.CharField(max_length=100, blank=True, null=True)
    details_of_project = models.TextField(blank=True, null=True)
    user_role = models.CharField(max_length=255, default='Employee')
    code = models.CharField(max_length=10, unique=True, blank=True)  # Code field for mapping
    skills = models.TextField(blank=True, null=True)
    disability = models.CharField(max_length=255, blank=True, null=True)
    disability_certificate = models.FileField(upload_to='disability_certificates/', blank=True, null=True)
    availability_of_work = models.CharField(max_length=255, blank=True, null=True)
    languages_known = models.CharField(max_length=255, blank=True, null=True)
    willing_to_relocate = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='employee_user_set',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='employee_user_permissions',
        blank=True,
    )

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

"""class JobExperience(models.Model):
    employee = models.ForeignKey('Employee', related_name='job_experiences', to_field='code', on_delete=models.CASCADE)
    job_role = models.CharField(max_length=255)
    employment_type = models.CharField(max_length=100, blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    location_type = models.CharField(max_length=100, blank=True, null=True)
    work_description = models.TextField(blank=True, null=True)
    def save(self, *args, **kwargs):
        employee = Employee.objects.filter(code=self.employee_code).first()
        if not employee:
            raise ValueError("Employee with this code does not exist.")
        self.employee_code = employee.code  # Optional: you can keep it for reference
        super().save(*args, **kwargs)"""
class JobExperience(models.Model):
    employee = models.ForeignKey('Employee', related_name='job_experiences', to_field='code', on_delete=models.CASCADE)
    job_role = models.CharField(max_length=255)
    employment_type = models.CharField(max_length=100, blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    location_type = models.CharField(max_length=100, blank=True, null=True)
    work_description = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.employee:
            raise ValueError("Employee must be assigned before saving the JobExperience.")
        # No need to check for employee code here since the ForeignKey already validates the relationship
        super().save(*args, **kwargs)

class Education(models.Model):
    employee = models.ForeignKey('Employee', related_name='educations', to_field='code', on_delete=models.CASCADE)
    degree_level = models.CharField(max_length=100)
    college = models.CharField(max_length=255, blank=True, null=True)
    field_of_study = models.CharField(max_length=255, blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    def save(self, *args, **kwargs):
        if not self.employee:
            raise ValueError("Employee must be assigned before saving the JobExperience.")
        # No need to check for employee code here since the ForeignKey already validates the relationship
        super().save(*args, **kwargs)
class Project(models.Model):
    employee = models.ForeignKey('Employee', related_name='projects', to_field='code', on_delete=models.CASCADE)
    project_title = models.CharField(max_length=255, blank=True, null=True)
    project_status = models.CharField(max_length=100, blank=True, null=True)
    project_description = models.TextField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)

# models.py
class Trainer(AbstractBaseUser, PermissionsMixin):
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    state = models.CharField(max_length=100)
    address = models.TextField()
    user_role = models.CharField(max_length=255, default='Trainer')
    willing_to_relocate = models.BooleanField(default=False)
   
    languages_known = models.CharField(max_length=255, blank=True, null=True)
    
    qualification = models.CharField(max_length=255, blank=True, null=True)
    availability_of_work = models.CharField(max_length=255, blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    training_subject = models.CharField(max_length=100)
   
    skills = models.TextField(blank=True, null=True)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)
    code = models.CharField(max_length=10, unique=True, blank=True)
    # File uploads
    aadhaar_card = models.FileField(upload_to='documents/aadhaar/', blank=True, null=True)
    pan_card = models.FileField(upload_to='documents/pan/', blank=True, null=True)
    resume = models.FileField(upload_to='documents/resumes/', blank=True, null=True)

    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='trainer_user_set',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='trainer_user_permissions',
        blank=True,
    )

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# models.py (continuation)

class Volunteer(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=255, blank=True, null=True)
    languages_known = models.CharField(max_length=255, blank=True, null=True)
    mobile_number = models.CharField(max_length=15)
    state = models.CharField(max_length=100)
    address = models.TextField()
    no_of_hours= models.CharField(max_length=100)
    purpose = models.TextField(max_length=1000, blank=True, null=True)
    user_role = models.CharField(max_length=255, default='Volunteer')
   
    availability_of_work = models.CharField(max_length=255, blank=True, null=True)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)
    code = models.CharField(max_length=10, unique=True, blank=True)
    # File uploads
    aadhaar_card = models.FileField(upload_to='documents/aadhaar/', blank=True, null=True)
    pan_card = models.FileField(upload_to='documents/pan/', blank=True, null=True)
    resume = models.FileField(upload_to='documents/resumes/', blank=True, null=True)

    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='volunteer_user_set',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='volunteer_user_permissions',
        blank=True,
    )

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# Job Model
from django.db import models
from django.utils import timezone
from django.utils.timezone import now
class Job(models.Model):
    
    job_title = models.CharField(max_length=255)  # jobtitle
    company_name = models.CharField(max_length=255)  # companyname
    employment_type = models.CharField(max_length=100)  # employementtype
    skills = models.TextField()  # skills
    code = models.CharField(max_length=10, unique=True, blank=True)
    department = models.CharField(max_length=255)  # department
    qualification_required=models.CharField(max_length=255)
    industry = models.CharField(max_length=255)  # industry
    work_mode = models.CharField(max_length=100)  # workmode (e.g., Remote, On-site, Hybrid)
    state = models.CharField(max_length=100)  # state
    location = models.CharField(max_length=255)  # location
    description = models.TextField()  # description
    salary_offered = models.DecimalField(max_digits=10, decimal_places=2)  # salaryoffered
    disability_eligible = models.CharField(max_length=100)  # disabiltyeligibiled
    experience_required = models.CharField(max_length=100)  # expereience required
    company_website = models.URLField(null=True, blank=True)  # websiteof comapny
    number_of_positions = models.IntegerField()  # no of positions
    notice_period = models.CharField(max_length=100)  # noticeperiod
    activation_status = models.BooleanField(default=True)
    posted_by = models.CharField(max_length=255, null=True, blank=True)
    posted_date = models.DateField(auto_now_add=True)
    


    def __str__(self):
        return f"{self.job_title} at {self.company_name}"



# Class Model
class Class(models.Model):
    class_name = models.CharField(max_length=255)
    posted_by_employer = models.ForeignKey(Employer, null=True, blank=True, on_delete=models.CASCADE)
    posted_by_employee = models.ForeignKey(Employee, null=True, blank=True, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.class_name
class JobApplication(models.Model):
    job = models.ForeignKey(Job, to_field='code', on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, to_field='code', on_delete=models.CASCADE)
    applied_status = models.BooleanField(default=True)  # Set to True on application
    shortlisted_status = models.BooleanField(default=False)
    onboarded_status = models.BooleanField(default=False)
    code = models.CharField(max_length=10, blank=True, null=True)  # New field for the application code
    def __str__(self):
        return f"Application for {self.job.job_title} by {self.employee.first_name} {self.employee.last_name}"
from django.db import models


from django.db import models
from django.conf import settings

class ResumeUpload(models.Model):
    employee = models.ForeignKey('Employee', on_delete=models.CASCADE)  # Ensure this is correct
    resume = models.FileField(upload_to='resumes/')
    video_resume = models.FileField(upload_to='video_resumes/')
    code = models.CharField(max_length=20, unique=True, blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.code:
            self.code = 'RES' + str(self.pk)  # You can change this logic to generate a custom code
        super().save(*args, **kwargs)



from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=Employer)
def set_employer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'AJC{instance.id}'
        instance.save()

@receiver(post_save, sender=Employee)
def set_employee_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'AJE{instance.id}'
        instance.save()

@receiver(post_save, sender=Job)
def set_job_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'AJ{instance.id}'
        instance.save()
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Trainer, Volunteer

@receiver(post_save, sender=Trainer)
def set_trainer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'AJT{instance.id}'
        instance.save()

@receiver(post_save, sender=Volunteer)
def set_volunteer_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        instance.code = f'AJV{instance.id}'
        instance.save()
from django.db import models
@receiver(post_save, sender=JobApplication)
def set_job_application_code(sender, instance, created, **kwargs):
    if created and not instance.code:
        # Assuming the job code is generated like 'AJ<id>'
        instance.code = f'AJA{instance.id}'  # You can adjust this logic if needed
        instance.save()
from django.db import models
from ajapp.models import Employer, Employee, Trainer, Volunteer

class UserProfile(models.Model):
    user_choices = [
        ('Employer', 'Employer'),
        ('Employee', 'Employee'),
        ('Trainer', 'Trainer'),
        ('Volunteer', 'Volunteer'),
    ]
    
    user_code = models.CharField(max_length=255)
    user_type = models.CharField(max_length=20, choices=user_choices)
    profile_image = models.ImageField(upload_to='profile_images/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user_type} Profile for {self.user_code}"
from django.db import models
from django.contrib.auth.models import AbstractBaseUser

class Admin(AbstractBaseUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    code = models.CharField(max_length=20, unique=True, blank=True, null=True)

    USERNAME_FIELD = 'email'

    def __str__(self):
        return self.email
