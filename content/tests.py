import shutil
import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Article, GalleryPhoto

MEDIA_SEMENTARA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=MEDIA_SEMENTARA)
class ContentTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(MEDIA_SEMENTARA, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.staff = User.objects.create_user('admin', password='x', is_staff=True)
        self.article = Article.objects.create(title='Keraton', body='Isi artikel')

    def test_halaman_publik(self):
        for url in [reverse('content:article_list'), self.article.get_absolute_url(),
                    reverse('content:gallery')]:
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_pengunjung_tidak_bisa_menghapus(self):
        self.client.post(reverse('content:article_delete', args=[self.article.pk]))
        self.assertTrue(Article.objects.exists())

    def test_crud_artikel(self):
        self.client.force_login(self.staff)
        self.client.post(reverse('content:article_create'), {'title': 'Baru', 'body': 'A'})
        article = Article.objects.get(title='Baru')
        self.client.post(reverse('content:article_update', args=[article.pk]),
                         {'title': 'Ubah', 'body': 'B'})
        article.refresh_from_db()
        self.assertEqual(article.title, 'Ubah')
        self.client.post(reverse('content:article_delete', args=[article.pk]))
        self.assertFalse(Article.objects.filter(pk=article.pk).exists())

    def test_unggah_foto(self):
        self.client.force_login(self.staff)
        buffer = BytesIO()
        Image.new('RGB', (10, 10)).save(buffer, 'PNG')
        foto = SimpleUploadedFile('a.png', buffer.getvalue(), content_type='image/png')
        self.client.post(reverse('content:photo_upload'), {'title': 'Foto', 'images': foto})
        self.assertEqual(GalleryPhoto.objects.count(), 1)
        self.assertEqual(self.client.get(reverse('content:gallery')).status_code, 200)

    def test_file_ikut_terhapus(self):
        photo = GalleryPhoto.objects.create(
            title='Hapus', image=SimpleUploadedFile('b.jpg', b'isi'))
        storage, nama = photo.image.storage, photo.image.name
        photo.delete()
        self.assertFalse(storage.exists(nama))

    def test_galeri_dikelompokkan_per_tempat(self):
        for judul in ['Depan', 'Pendopo']:
            GalleryPhoto.objects.create(title=judul, place='Keraton', image='gallery/x.jpg')
        response = self.client.get(reverse('content:gallery'))
        self.assertContains(response, '>Keraton</h2>', count=1)

    def test_unggah_beberapa_foto(self):
        self.client.force_login(self.staff)
        files = []
        for nama in ['a.png', 'b.png']:
            buffer = BytesIO()
            Image.new('RGB', (10, 10)).save(buffer, 'PNG')
            files.append(SimpleUploadedFile(nama, buffer.getvalue(), content_type='image/png'))
        self.client.post(reverse('content:photo_upload'),
                         {'place': 'Keraton', 'title': 'Keraton', 'images': files})
        self.assertEqual(GalleryPhoto.objects.filter(place='Keraton').count(), 2)
