from django.urls import path
from . import views

urlpatterns = [
    path("", views.article_list, name="home"),
    path("article/<int:pk>/", views.article_detail, name="article_detail"),
    path("article/new/", views.article_create, name="article_create"),
    path("article/<int:pk>/edit/", views.article_edit, name="article_edit"),
    path("article/<int:pk>/delete/", views.article_delete, name="article_delete"),
    path("article/<int:pk>/rate/", views.rate_article, name="rate_article"),
    path("category/<str:category_name>/", views.category_page, name="category_page"),
    path("add/", views.article_create, name="add_article"),

]
