from django.urls import path, include
from rest_framework.routers import DefaultRouter


router = DefaultRouter()

from .views import *
from django.urls import path
from .views import EmployerSignupView
urlpatterns = [
    path('', include(router.urls)),
    path('employer_signup/', EmployerSignupView.as_view(), name='employer_signup'),
    path('verify_employer_link/<uuid:token>/', VerifyEmployerLinkView.as_view(), name='verify_employer_link'),
    path('employee_signup/', EmployeeSignupView.as_view(), name='employee_signup'),
    path('verify_employee_link/<uuid:token>/', VerifyEmployeeLinkView.as_view(), name='verify_employee_link'),
    path('employer_login/', EmployerLoginView.as_view(), name='employer_login'),
    path('employee_login/', EmployeeLoginView.as_view(), name='employee-login'),

]
