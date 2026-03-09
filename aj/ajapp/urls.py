from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.conf import settings
from django.conf.urls.static import static

# Initialize the router
router = DefaultRouter()

from .views import *

urlpatterns = [
    # Main router URL
    path('', include(router.urls)),

    # Authentication and Sign Up
    path('user_login/', LoginView.as_view(), name='user_login'),
    path('forgot_password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('reset_password/<uuid:token>/', ResetPasswordView.as_view(), name='reset_password'),
    
    # Employer routes
    path('employer_signup/', EmployerSignupView.as_view(), name='employer_signup'),
    path('verify_employer_link/<uuid:token>/', VerifyEmployerLinkView.as_view(), name='verify_employer_link'),
    
    # Employee routes
    path('employee_signup/', EmployeeSignupView.as_view(), name='employee_signup'),
    path('verify_employee_link/<uuid:token>/', VerifyEmployeeLinkView.as_view(), name='verify_employee_link'),
    
    # Trainer and Volunteer routes
    path('trainer_signup/', TrainerSignupView.as_view(), name='trainer_signup'),
    path('volunteer_signup/', VolunteerSignupView.as_view(), name='volunteer_signup'),
    path('verify/trainer/<uuid:token>/', VerifyTrainerLinkView.as_view(), name='verify_trainer_link'),
    path('verify/volunteer/<uuid:token>/', VerifyVolunteerLinkView.as_view(), name='verify_volunteer_link'),
    
    # Job creation and management
    path('add_jobs/', JobCreateView.as_view(), name='job-create'),
    path('jobs/', GetJobsView.as_view(), name='get_jobs'),
    
    path('jobs_shorts/', jobs_short.as_view(), name='jobs_short'),
    path('jobs_on/', jobs_on.as_view(), name='jobs_on'),
    path('jobs/delete/<str:code>/', DeleteJobView.as_view(), name='delete_job'),
    path('jobs/edit/<str:code>/', JobEditView.as_view(), name='edit_job'),
    path('jobs/deactivate/<str:code>/', DeactivateJobView.as_view(), name='deactivate-job'),

    # Job application routes
    path('jobs_list/', JobListView.as_view(), name='my_posted_jobs'),
    path('apply_job/', ApplyJobView.as_view(), name='apply-job'),
    path('onboarded_jobs/', OnboardedJobsView.as_view(), name='onboarded_jobs'),
    path('shortlisted_jobs/', ShortlistedJobsView.as_view(), name='shortlisted_jobs'),
    path('applied_jobs/', AppliedJobsView.as_view(), name='applied_jobs'),
    path('employers_list/', EmployerListView.as_view(), name='list_employers'),
    path('employees_list/', EmployeeListView.as_view(), name='list_employees'),
    path('trainers_list/', TrainerListView.as_view(), name='list_trainers'),
    path('volunteers_list/', VolunteerListView.as_view(), name='list_volunteers'),
    path('A_employerJobsView/', AemployerJobsView.as_view(), name='A_employerJobsView'),
    # Job application actions
    path('job_applications/<str:job_id>/', JobApplicationsLists.as_view(), name='job-applications-list'),
    
    path('onboarded_job_applications/<str:job_id>/', JobApplications_onboarded_Lists.as_view(), name='job-applications-onboardedlist'),
    path('shortlisted_job_applications/<str:job_id>/', JobApplications_shortlisted_Lists.as_view(), name='job-applications-shortlistedlist'),
    path('shortlist_application/<str:application_code>/', ShortlistJobApplicationView.as_view(), name='shortlist-job-application'),
    path('onboard_application/<str:application_code>/', OnboardJobApplicationView.as_view(), name='onboard-job-application'),
    
    # User role and applied candidates routes
    path('get_role/', GetUserRoleView.as_view(), name='view_role'),
    path('applied_candidates/<str:job_code>/', AppliedCandidatesView.as_view(), name='applied-candidates'),
    
    # File upload routes
    path('upload_resume/', ResumeUploadView.as_view(), name='upload_resume'),
    path('create_admin/', AdminCreateView.as_view(), name='create_admin'),
    path('userprofile_Update/', UserProfileUpdateView.as_view(), name='user_profile'),
    path('user_profile/', UserProfileView.as_view(), name='user_profile'),
     path('upload-profile-image/', ProfileImageUploadView.as_view(), name='upload-profile-image'),
]

# Static files for media in debug mode
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
