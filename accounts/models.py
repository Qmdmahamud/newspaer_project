from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    is_editor = models.BooleanField(default=False)
    is_viewer = models.BooleanField(default=True)

class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} Profile"

# from rest_framework import serializers
# from django.contrib.auth import get_user_model
# from .models import Profile

# User = get_user_model()

# class ProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Profile
#         fields = ['bio', 'avatar']

# class CustomUserSerializer(serializers.ModelSerializer):
#     profile = ProfileSerializer(read_only=True)

#     class Meta:
#         model = User
#         fields = ['id', 'username', 'email', 'is_active', 'is_editor', 'is_viewer', 'profile']



# from django.db import models

# # Create your models here.
# from django.contrib.auth.models import AbstractUser
# from django.db import models

# class CustomUser(AbstractUser):
#     is_editor = models.BooleanField(default=False)   # Admin/Editor
#     is_viewer = models.BooleanField(default=True)    # Normal subscriber/viewer

# class Profile(models.Model):
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
#     bio = models.TextField(blank=True, null=True)
#     avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

#     def __str__(self):
#         return f"{self.user.username} Profile"
