from django.db import models
import uuid
from django.contrib.auth.hashers import check_password
class Item(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
class Employer(models.Model):
    company_name = models.CharField(max_length=255)
    company_contact = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    company_size = models.CharField(max_length=255)
    head_first_name = models.CharField(max_length=255)
    head_last_name = models.CharField(max_length=255)
    head_email = models.EmailField(unique=True)
    head_contact = models.CharField(max_length=10)
    password = models.CharField(max_length=255)
    is_active = models.BooleanField(default=False)
    token_created_at = models.DateTimeField(auto_now_add=True)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False)
    job_role = models.CharField(max_length=255, default='Employer')
    def check_password(self, raw_password):
        return check_password(raw_password, self.password)
    
    def __str__(self):
        return self.email




class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=15)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    password = models.CharField(max_length=128)  # You should hash this
    address = models.TextField()
    is_active = models.BooleanField(default=False)
    verification_token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    token_created_at = models.DateTimeField(auto_now_add=True)
    job_role = models.CharField(max_length=255, default='Employee')
    def check_password(self, raw_password):
        return check_password(raw_password, self.password)
    def __str__(self):
        return f"{self.first_name} {self.last_name}"