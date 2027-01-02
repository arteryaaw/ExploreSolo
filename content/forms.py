from django import forms

from .models import Article, GalleryPhoto, validate_ukuran_gambar


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.ImageField):
    """ImageField yang menerima beberapa file sekaligus."""

    widget = MultipleFileInput

    def clean(self, data, initial=None):
        files = data if isinstance(data, (list, tuple)) else [data]
        return [super(MultipleImageField, self).clean(file, initial) for file in files or [None]]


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
    images = MultipleImageField(label='Foto (bisa pilih beberapa)',
                                validators=[])

    class Meta:
        model = GalleryPhoto
        fields = ['place', 'title']

    def clean_images(self):
        files = self.cleaned_data['images']
        for file in files:
            validate_ukuran_gambar(file)
        return files
