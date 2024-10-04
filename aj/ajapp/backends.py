from django.contrib.auth.backends import ModelBackend
from .models import *
import logging

logger = logging.getLogger(__name__)

class EmailBackend(ModelBackend):
    def authenticate(self, request, email=None, password=None, **kwargs):
        try:
            employer = Employer.objects.get(email=email)
        except Employer.DoesNotExist:
            return None

        if employer.check_password(password):
            return employer
        return None

