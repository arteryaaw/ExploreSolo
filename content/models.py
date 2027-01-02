from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.urls import reverse


def validate_ukuran_gambar(file):
    if file.size > 5 * 1024 * 1024:
        raise ValidationError('Ukuran gambar maksimal 5 MB.')


class Article(models.Model):
    title = models.CharField('judul', max_length=200)
    body = models.TextField('isi')
    image = models.ImageField('gambar', upload_to='articles/', blank=True,
                              validators=[validate_ukuran_gambar])
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                               null=True, blank=True, verbose_name='penulis')
    created_at = models.DateTimeField('dibuat', auto_now_add=True)
    updated_at = models.DateTimeField('diperbarui', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'artikel'
        verbose_name_plural = 'artikel'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('content:article_detail', args=[self.pk])


class GalleryPhoto(models.Model):
    title = models.CharField('judul', max_length=150)
    place = models.CharField('tempat', max_length=100, blank=True,
                             help_text='Contoh: Keraton Surakarta. Nama yang sama dikelompokkan.')
    image = models.ImageField('foto', upload_to='gallery/',
                              validators=[validate_ukuran_gambar])
    caption = models.CharField('keterangan', max_length=255, blank=True)
    uploaded_at = models.DateTimeField('diunggah', auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'foto galeri'
        verbose_name_plural = 'foto galeri'

    def __str__(self):
        return self.title


@receiver(post_delete, sender=Article)
@receiver(post_delete, sender=GalleryPhoto)
def hapus_file_gambar(sender, instance, **kwargs):
    """Hapus file gambar dari media/ saat datanya dihapus."""
    if instance.image:
        instance.image.delete(save=False)
