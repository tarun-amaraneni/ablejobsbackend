# api/custom_email_backend.py
import smtplib
import ssl
from django.core.mail.backends.smtp import EmailBackend
import certifi

class CustomEmailBackend(EmailBackend):
    def open(self, *args, **kwargs):
        context = ssl.create_default_context(cafile=certifi.where())
        self.connection = smtplib.SMTP(self.host, self.port)
        self.connection.starttls(context=context)
        self.connection.login(self.username, self.password)
