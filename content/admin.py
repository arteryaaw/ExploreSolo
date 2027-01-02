from django.contrib import admin

from .models import Article, GalleryPhoto


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at']
    search_fields = ['title', 'body']


@admin.register(GalleryPhoto)
class GalleryPhotoAdmin(admin.ModelAdmin):
    list_display = ['title', 'place', 'uploaded_at']
    search_fields = ['title', 'caption']
