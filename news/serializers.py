from rest_framework import serializers
from .models import Article, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class ArticleSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    author = serializers.StringRelatedField()
    
    class Meta:
        model = Article
        fields = ['id', 'headline', 'body', 'author', 'category', 'publishing_time', 'average_rating']
