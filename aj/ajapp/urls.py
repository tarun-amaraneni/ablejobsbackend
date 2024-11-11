from django.urls import path, include
from rest_framework.routers import DefaultRouter


router = DefaultRouter()

from .views import *
from django.urls import path
from .views import EmployerSignupView
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', include(router.urls)),
    path('employer_signup/', EmployerSignupView.as_view(), name='employer_signup'),
    path('verify_employer_link/<uuid:token>/', VerifyEmployerLinkView.as_view(), name='verify_employer_link'),
    path('employee_signup/', EmployeeSignupView.as_view(), name='employee_signup'),
    path('verify_employee_link/<uuid:token>/', VerifyEmployeeLinkView.as_view(), name='verify_employee_link'),
    path('user_login/', LoginView.as_view(), name='user_login'),
    path('forgot_password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('reset_password/<uuid:token>/', ResetPasswordView.as_view(), name='reset_password'),
    path('add_jobs/', JobCreateView.as_view(), name='job-create'),
    path('jobs/', GetJobsView.as_view(), name='get_jobs'),
    path('jobs/delete/<str:code>/', DeleteJobView.as_view(), name='delete_job'),
    path('jobs/edit/<str:code>/', EditJobView.as_view(), name='edit_job'),
    path('jobs/deactivate/<str:code>/', DeactivateJobView.as_view(), name='deactivate-job'),
    path('trainer_signup/', TrainerSignupView.as_view(), name='trainer_signup'),
    path('volunteer_signup/', VolunteerSignupView.as_view(), name='volunteer_signup'),
    path('verify/trainer/<uuid:token>/', VerifyTrainerLinkView.as_view(), name='verify_trainer_link'),
    path('verify/volunteer/<uuid:token>/', VerifyVolunteerLinkView.as_view(), name='verify_volunteer_link'),
    path('jobs_list/', GetEmployerPostedJobsView.as_view(), name='my_posted_jobs'),
    path('apply_job/', ApplyJobView.as_view(), name='apply-job'),
    path('onboarded_jobs/', OnboardedJobsView.as_view(), name='apply-job'),
    path('shortlisted_jobs/', ShortlistedJobsView.as_view(), name='apply-job'),
    path('applied_jobs/', AppliedJobsView.as_view(), name='apply-job'),
    path('job_applications/<str:job_id>', JobApplicationsLists.as_view(), name='job-applications-list'),
    path('shortlist_application/<str:application_code>/', ShortlistJobApplicationView.as_view(), name='shortlist-job-application'),
    path('onboard_application/<str:application_code>/', OnboardJobApplicationView.as_view(), name='onboard-job-application'),
    path('get_role/', GetUserRoleView.as_view(), name='view_role'),
    path('applied_candidates/<str:job_code>/', AppliedCandidatesView.as_view(), name='applied-candidates'),
    path('upload_resume/', ResumeUploadView.as_view(), name='upload_resume'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)