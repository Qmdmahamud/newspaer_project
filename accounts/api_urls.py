from django.urls import path
from .api_views import register_api, activate_api, login_api, profile_api

urlpatterns = [
    path('register/', register_api, name='register-api'),
    path('activate/<uidb64>/<token>/', activate_api, name='activate-api'),
    path('login/', login_api, name='login-api'),
    path('profile/', profile_api, name='profile-api'),
]
