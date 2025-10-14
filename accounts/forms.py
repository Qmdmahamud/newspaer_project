from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


# from django import forms
from django.contrib.auth.forms import AuthenticationForm

class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-input'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input'}))

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ("username", "email", "password1", "password2", "is_editor", "is_viewer")

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already taken")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']  # ✅ email assign করা হলো
        if commit:
            user.save()
        return user


# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(required=True)  # email include করলাম
#     class Meta:
#         model = CustomUser
#         fields = ("username", "email", "password1", "password2", "is_editor", "is_viewer")
    
#     def clean_email(self):
#         email = self.cleaned_data.get('email')
#         if CustomUser.objects.filter(email=email).exists():
#             raise forms.ValidationError("This email is already taken")
#         return email