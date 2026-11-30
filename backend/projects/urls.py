
from django.urls import path
from .views import (ApplyToRequirementAPIView, MyApplicationsAPIView, 
                    ProjectListCreateAPIView,ProjectDetailAPIView, 
                    WithdrawApplicationAPIView,ProjectApplicationsAPIView,
                    AcceptApplicationAPIView,RejectApplicationAPIView,)

urlpatterns = [
    path('', ProjectListCreateAPIView.as_view(), name='project_list_create'),
    path('<int:pk>/', ProjectDetailAPIView.as_view(), name='project_detail'),
    path('requirements/<int:requirement_id>/apply/', ApplyToRequirementAPIView.as_view(), name='apply_to_requirement'),
    path('applications/me/', MyApplicationsAPIView.as_view(), name='my_applications'),
    path('applications/<int:application_id>/withdraw/', WithdrawApplicationAPIView.as_view(), name='withdraw_application'),
    path('<int:project_id>/applications/', ProjectApplicationsAPIView.as_view(), name='project_applications'),
    path('applications/<int:application_id>/accept/', AcceptApplicationAPIView.as_view(),name='accept_application'),
    path('applications/<int:application_id>/reject/', RejectApplicationAPIView.as_view(), name='reject_application'),
]
