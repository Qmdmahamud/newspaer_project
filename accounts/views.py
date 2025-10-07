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
from .forms import CustomLoginForm  # তোমার form
from django.contrib.auth import authenticate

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
