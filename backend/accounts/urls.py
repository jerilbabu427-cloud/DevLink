from django.urls import path
from .views import RegisterAPIView,LoginAPIView,CurrentUserAPIView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register' ),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('me/', CurrentUserAPIView.as_view(), name='current_user'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]