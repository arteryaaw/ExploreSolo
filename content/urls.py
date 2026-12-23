from django.urls import path

from . import views

app_name = 'content'

urlpatterns = [
    path('articles/', views.article_list, name='article_list'),
    path('articles/add/', views.article_create, name='article_create'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
    path('articles/<int:pk>/edit/', views.article_update, name='article_update'),
    path('articles/<int:pk>/delete/', views.article_delete, name='article_delete'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/add/', views.photo_upload, name='photo_upload'),
    path('gallery/<int:pk>/delete/', views.photo_delete, name='photo_delete'),
]
