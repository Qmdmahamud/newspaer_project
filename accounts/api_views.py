from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model, authenticate, login
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from .serializers import CustomUserSerializer
from .models import Profile

User = get_user_model()

# -----------------------------
# Register API
# -----------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already exists"}, status=400)

    user = User.objects.create_user(username=username, email=email, password=password, is_active=False)
    # Email verification token
    uidb64 = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    # Normally send email here

    return Response({"message": "User created. Check email to activate.", "uidb64": uidb64, "token": token})

# -----------------------------
# Activate API
# -----------------------------
@api_view(['GET'])
@permission_classes([AllowAny])
def activate_api(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        return Response({"error": "Invalid link"}, status=400)

    if default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return Response({"message": "Account activated"})
    return Response({"error": "Invalid token"}, status=400)

# -----------------------------
# Login API
# -----------------------------
@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(request, username=username, password=password)
    if user:
        login(request, user)
        serializer = CustomUserSerializer(user)
        return Response(serializer.data)
    return Response({"error": "Invalid credentials"}, status=400)

# -----------------------------
# Profile API
# -----------------------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_api(request):
    serializer = CustomUserSerializer(request.user)
    return Response(serializer.data)


# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import AllowAny, IsAuthenticated
# from rest_framework.response import Response
# from news.models import Article, Category
# from news.serializers import ArticleSerializer, CategorySerializer
# from rest_framework import status
# from django.shortcuts import get_object_or_404

# # ---------------------------
# # List all articles
# # ---------------------------
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def article_list_api(request):
#     articles = Article.objects.all().order_by('-publishing_time')
#     serializer = ArticleSerializer(articles, many=True)
#     return Response(serializer.data)

# # ---------------------------
# # Article detail
# # ---------------------------
# @api_view(['GET'])
# @permission_classes([AllowAny])
# def article_detail_api(request, pk):
#     article = get_object_or_404(Article, pk=pk)
#     serializer = ArticleSerializer(article)
#     return Response(serializer.data)

# # ---------------------------
# # Rate article
# # ---------------------------
# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def rate_article_api(request, pk):
#     article = get_object_or_404(Article, pk=pk)
#     score = int(request.data.get('score', 0))
#     if score < 0 or score > 4:
#         return Response({"error": "Score must be between 0-4"}, status=status.HTTP_400_BAD_REQUEST)

#     rating, created = article.ratings.update_or_create(
#         user=request.user,
#         defaults={"score": score}
#     )
#     # Update average
#     ratings = article.ratings.all()
#     avg = sum(r.score for r in ratings) / ratings.count()
#     article.average_rating = round(avg, 2)
#     article.save()

#     return Response({"success": "Article rated", "average_rating": article.average_rating})
