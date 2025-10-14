# accounts/api_views.py

# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.response import Response
# from rest_framework import status
# from django.contrib.auth import authenticate, login
# from django.contrib.auth import get_user_model
# from django.contrib.sites.shortcuts import get_current_site
# from django.template.loader import render_to_string
# from django.core.mail import EmailMessage
# from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
# from django.utils.encoding import force_bytes, force_str
# from django.contrib.auth.tokens import default_token_generator
# from .serializers import CustomUserSerializer
# from .forms import CustomUserCreationForm

# User = get_user_model()

# # ---------------------------
# # Register API
# # ---------------------------
# @api_view(['POST'])
# @permission_classes([AllowAny])
# def register_api(request):
#     """
#     post:
#     Register a new user and send activation email.
#     """
#     form = CustomUserCreationForm(request.data)
#     if form.is_valid():
#         user = form.save(commit=False)
#         user.is_active = False
#         user.save()

#         # Email verification
#         current_site = get_current_site(request)
#         subject = "Activate Your Account"
#         message = render_to_string("accounts/activation_email.html", {
#             "user": user,
#             "domain": current_site.domain,
#             "uidb64": urlsafe_base64_encode(force_bytes(user.pk)),
#             "token": default_token_generator.make_token(user),
#         })
#         email = EmailMessage(subject, message, to=[user.email])
#         email.send()

#         return Response({"detail": "Registration successful. Check your email to activate account."}, status=status.HTTP_201_CREATED)
#     return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)

# # ---------------------------
# # Activate API
# # ---------------------------
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def activate_api(request, uidb64, token):
#     """
#     get:
#     Activate user account from email link.
#     """
#     try:
#         uid = force_str(urlsafe_base64_decode(uidb64))
#         user = User.objects.get(pk=uid)
#     except (TypeError, ValueError, OverflowError, User.DoesNotExist):
#         return Response({"error": "Invalid activation link."}, status=status.HTTP_400_BAD_REQUEST)

#     if default_token_generator.check_token(user, token):
#         user.is_active = True
#         user.save()
#         login(request, user)
#         return Response({"detail": "Account activated successfully."})
#     return Response({"error": "Activation link invalid."}, status=status.HTTP_400_BAD_REQUEST)

# # ---------------------------
# # Login API
# # ---------------------------
# @api_view(['POST'])
# @permission_classes([AllowAny])
# def login_api(request):
#     """
#     post:
#     Login user with username and password.
#     """
#     username = request.data.get('username')
#     password = request.data.get('password')
#     user = authenticate(request, username=username, password=password)
#     if user is not None:
#         if not user.is_active:
#             return Response({"error": "Account is not activated."}, status=status.HTTP_403_FORBIDDEN)
#         login(request, user)
#         serializer = CustomUserSerializer(user)
#         return Response(serializer.data)
#     return Response({"error": "Invalid credentials."}, status=status.HTTP_401_UNAUTHORIZED)

# # ---------------------------
# # Profile API
# # ---------------------------
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def profile_api(request):
#     """
#     get:
#     Get logged-in user's profile.
#     """
#     serializer = CustomUserSerializer(request.user)
#     return Response(serializer.data)




from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.core.mail import EmailMessage
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth import get_user_model
from .forms import CustomUserCreationForm

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import CustomLoginForm  
from django.contrib.auth import authenticate
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.contrib import messages

def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("homepage")

def custom_login(request):
    if request.method == "POST":
        form = CustomLoginForm(request.POST, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')  # হোমপেজে redirect
    else:
        form = CustomLoginForm()
    return render(request, "accounts/login.html", {"form": form})

@login_required
def profile(request):
    return render(request, "accounts/profile.html")


User = get_user_model()

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False #activation email permission
            user.save()

            # Email verification
            current_site = get_current_site(request)
            subject = "Activate Your Account"
            message = render_to_string("accounts/activation_email.html", {
                "user": user,
                "domain": current_site.domain,
                # "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                "uidb64": urlsafe_base64_encode(force_bytes(user.pk)),  # ✅ ঠিক নাম
                "token": default_token_generator.make_token(user),
            })
            email = EmailMessage(subject, message, to=[user.email])
            email.send()

            return render(request, "accounts/check_email.html")
    else:
        form = CustomUserCreationForm()
    return render(request, "accounts/register.html", {"form": form})


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        login(request, user)
        return redirect("profile")
    else:
        return render(request, "accounts/activation_invalid.html")
