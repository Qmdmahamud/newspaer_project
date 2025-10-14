
# news/api_views.py

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from news.models import Article, Category, Rating
from .serializers import ArticleSerializer, CategorySerializer

# ---------------------------
# Article List
# ---------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def article_list_api(request):
    """
    get:
    Return all articles or filter by category.
    """
    selected_category = request.GET.get("category")
    if selected_category:
        articles = Article.objects.filter(category__name=selected_category).order_by("-publishing_time")
    else:
        articles = Article.objects.all().order_by("-publishing_time")
    serializer = ArticleSerializer(articles, many=True)
    return Response(serializer.data)

# ---------------------------
# Article Detail
# ---------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def article_detail_api(request, pk):
    """
    get:
    Return a single article with 2 related articles.
    """
    article = get_object_or_404(Article, pk=pk)
    serializer = ArticleSerializer(article)
    
    related_articles = Article.objects.filter(category=article.category).exclude(pk=pk)[:2]
    related_serializer = ArticleSerializer(related_articles, many=True)
    
    return Response({
        "article": serializer.data,
        "related_articles": related_serializer.data
    })

# ---------------------------
# Create Article (Editor Only)
# ---------------------------
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def article_create_api(request):
    """
    post:
    Create a new article (editor only).
    """
    if not request.user.is_editor:
        return Response({"error": "Not authorized"}, status=status.HTTP_403_FORBIDDEN)
    
    serializer = ArticleSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(author=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ---------------------------
# Update Article (Editor Only)
# ---------------------------
@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def article_edit_api(request, pk):
    """
    put/patch:
    Update an article (author or superuser only).
    """
    article = get_object_or_404(Article, pk=pk)
    if request.user != article.author and not request.user.is_superuser:
        return Response({"error": "Not authorized"}, status=status.HTTP_403_FORBIDDEN)
    
    serializer = ArticleSerializer(article, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ---------------------------
# Delete Article (Editor Only)
# ---------------------------
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def article_delete_api(request, pk):
    """
    delete:
    Delete an article (author or superuser only).
    """
    article = get_object_or_404(Article, pk=pk)
    if request.user != article.author and not request.user.is_superuser:
        return Response({"error": "Not authorized"}, status=status.HTTP_403_FORBIDDEN)
    
    article.delete()
    return Response({"detail": "Article deleted successfully."}, status=status.HTTP_204_NO_CONTENT)

# ---------------------------
# Rate Article
# ---------------------------
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def rate_article_api(request, pk):
    """
    post:
    Rate an article (score required).
    """
    article = get_object_or_404(Article, pk=pk)
    score = request.data.get("score")
    if score is None:
        return Response({"error": "Score is required."}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        score = int(score)
    except ValueError:
        return Response({"error": "Score must be an integer."}, status=status.HTTP_400_BAD_REQUEST)

    rating, created = Rating.objects.update_or_create(
        user=request.user,
        article=article,
        defaults={"score": score}
    )
    
    # Update average rating
    ratings = article.ratings.all()
    avg = sum(r.score for r in ratings) / ratings.count()
    article.average_rating = round(avg, 2)
    article.save()
    
    return Response({"average_rating": article.average_rating})

# ---------------------------
# Category Page
# ---------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def category_page_api(request, category_name):
    """
    get:
    Get all articles of a category, ordered by average rating.
    """
    category = get_object_or_404(Category, name=category_name)
    articles = category.articles.all().order_by("-average_rating")
    serializer = ArticleSerializer(articles, many=True)
    return Response({
        "category": category.name,
        "articles": serializer.data
    })

# ---------------------------
# Homepage Articles
# ---------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def homepage_api(request):
    """
    get:
    Return all articles for homepage.
    """
    articles = Article.objects.all().order_by("-publishing_time")
    serializer = ArticleSerializer(articles, many=True)
    return Response(serializer.data)