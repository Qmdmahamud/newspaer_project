from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .api_views import register_api, activate_api, login_api, profile_api

urlpatterns = [

    path("login/", views.custom_login, name="login"),  # custom login view
    path("logout/", views.logout_view, name="logout"),  # logout
    path("register/", views.register, name="register"),  # registration
    path("activate/<uidb64>/<token>/", views.activate, name="activate"),  # email activation
    path("profile/", views.profile, name="profile"),  # user profile
]
    # path('register/', register_api, name='register-api'),
    # path('activate/<uidb64>/<token>/', activate_api, name='activate-api'),
    # path('login/', login_api, name='login-api'),
    # path('profile/', profile_api, name='profile-api'),
    
    # path("register/", views.register, name="register"),
    # path("activate/<uidb64>/<token>/", views.activate, name="activate"),
    #  path("login/", auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    # path("login/", views.custom_login, name="login"),
    # path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
    # path("profile/", views.profile, name="profile"),
# ]
