from django.urls import path

from .views import MyProfileAPIView, RolesListAPIView, SkillsListAPIView, DeveloperDirectoryAPIView, OwnerProfileAPIView


urlpatterns = [
    path('me/', MyProfileAPIView.as_view(), name='my_profile'),
    path('skills/', SkillsListAPIView.as_view(), name='skills_list'),
    path('developers/', DeveloperDirectoryAPIView.as_view(),name='developer_directory'),
    path('owner/', OwnerProfileAPIView.as_view(), name='owner_profile'),
    path('roles/', RolesListAPIView.as_view(), name='roles_list'),
]
