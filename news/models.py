from django.db import models
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Article(models.Model):
    headline = models.CharField(max_length=255)
    body = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="articles")
    publishing_time = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    average_rating = models.FloatField(default=0.0)

    def __str__(self):
        return self.headline

class Rating(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="ratings")
    score = models.IntegerField(choices=[(i, str(i)) for i in range(0, 5)])  # 0-4
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "article")

    def __str__(self):
        return f"{self.user.username} rated {self.article} -> {self.score}"


# from rest_framework import serializers
# from .models import Article, Category, Rating
# from django.contrib.auth import get_user_model

# User = get_user_model()

# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['id', 'username', 'email']

# class CategorySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Category
#         fields = ['id', 'name']

# class ArticleSerializer(serializers.ModelSerializer):
#     category = CategorySerializer(read_only=True)
#     author = UserSerializer(read_only=True)

#     class Meta:
#         model = Article
#         fields = ['id', 'headline', 'body', 'category', 'author', 'publishing_time', 'average_rating']

# class RatingSerializer(serializers.ModelSerializer):
#     user = UserSerializer(read_only=True)
#     article = ArticleSerializer(read_only=True)

#     class Meta:
#         model = Rating
#         fields = ['id', 'user', 'article', 'score', 'created_at']



# from django.db import models

# # Create your models here.
# from django.db import models
# from django.conf import settings

# from django.db import models
# from django.contrib.auth import get_user_model

# User = get_user_model()

# class News(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     author = models.ForeignKey(User, on_delete=models.CASCADE)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)
#     published = models.BooleanField(default=False)  # ✅ admin চাইলে publish করবে

#     def __str__(self):
#         return self.title


# # class Category(models.Model):
# #     name = models.CharField(max_length=100, unique=True)

# #     def __str__(self):
# #         return self.name


# # class Article(models.Model):
# #     headline = models.CharField(max_length=255)
# #     body = models.TextField()
# #     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="articles")
# #     publishing_time = models.DateTimeField(auto_now_add=True)
# #     author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
# #     average_rating = models.FloatField(default=0.0)

# #     def __str__(self):
# #         return self.headline

# class Category(models.Model):
#     name = models.CharField(max_length=50)

#     def __str__(self):
#         return self.name

# class Article(models.Model):
#     headline = models.CharField(max_length=255)
#     body = models.TextField()
#     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="articles")
#     publishing_time = models.DateTimeField(auto_now_add=True)
#     author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     average_rating = models.FloatField(default=0.0)

#     def __str__(self):
#         return self.headline

    
# class Rating(models.Model):
#     user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="ratings")
#     score = models.IntegerField(choices=[(i, str(i)) for i in range(0, 5)])  # 0-4
#     created_at = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         unique_together = ("user", "article")  # একজন ইউজার একই article একবারই rate করতে পারবে

#     def __str__(self):
#         return f"{self.user.username} rated {self.article} -> {self.score}"

