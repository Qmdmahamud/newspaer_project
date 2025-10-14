from django.urls import path
from . import views
from .api_views import (
    article_list_api, article_detail_api, article_create_api, article_edit_api, 
    article_delete_api, rate_article_api, category_page_api, homepage_api
)

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('', homepage_api, name='homepage-api'), 
    path('articles/', article_list_api, name='article-list-api'),
    path('articles/<int:pk>/', article_detail_api, name='article-detail-api'),
    path('articles/create/', article_create_api, name='article-create-api'),
    path('articles/<int:pk>/edit/', article_edit_api, name='article-edit-api'),
    path('articles/<int:pk>/delete/', article_delete_api, name='article-delete-api'),
    path('articles/<int:pk>/rate/', rate_article_api, name='rate-article-api'),
    path('category/<str:category_name>/', category_page_api, name='category-page-api'),
    # path('homepage/', homepage_api, name='homepage-api'),
]



# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.article_list, name="home"),
#     path("article/<int:pk>/", views.article_detail, name="article_detail"),
#     path("article/new/", views.article_create, name="article_create"),
#     path("article/<int:pk>/edit/", views.article_edit, name="article_edit"),
#     path("article/<int:pk>/delete/", views.article_delete, name="article_delete"),
#     path("article/<int:pk>/rate/", views.rate_article, name="rate_article"),
#     path("category/<str:category_name>/", views.category_page, name="category_page"),
#     path("add/", views.article_create, name="add_article"),

# ]
