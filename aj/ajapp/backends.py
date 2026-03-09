# ajapp/backends.py

from django.contrib.auth.backends import ModelBackend
from ajapp.models import Employer, Employee

class EmailBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        # Attempt to authenticate as an Employer
        employer = Employer.objects.filter(email=username).first()
        if employer and employer.check_password(password):  # Validate password for Employer
            return employer

        # If Employer authentication fails, try to authenticate as an Employee
        employee = Employee.objects.filter(email=username).first()
        if employee and employee.check_password(password):  # Validate password for Employee
            return employee

        return None

    def get_user(self, user_id):
        # Try to get the user from both models
        try:
            return Employer.objects.get(pk=user_id)
        except Employer.DoesNotExist:
            try:
                return Employee.objects.get(pk=user_id)
            except Employee.DoesNotExist:
                return None
