from django import forms

from .models import Article, GalleryPhoto


class BootstrapForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class ArticleForm(BootstrapForm):
    class Meta:
        model = Article
        fields = ['title', 'body', 'image']


class GalleryPhotoForm(BootstrapForm):
    class Meta:
        model = GalleryPhoto
        fields = ['title', 'image', 'caption']
