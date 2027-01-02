from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ArticleForm, GalleryPhotoForm
from .models import Article, GalleryPhoto

# Hanya akun staff (pengelola) yang boleh menambah, mengubah, dan menghapus.
staff_required = user_passes_test(lambda user: user.is_staff)


def article_list(request):
    page = Paginator(Article.objects.all(), 6).get_page(request.GET.get('page'))
    return render(request, 'content/article_list.html', {'page': page})


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'content/article_detail.html', {'article': article})


@staff_required
def article_create(request):
    form = ArticleForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        article = form.save(commit=False)
        article.author = request.user
        article.save()
        messages.success(request, 'Artikel ditambahkan.')
        return redirect(article)
    return render(request, 'content/form.html', {'form': form, 'heading': 'Tambah artikel'})


@staff_required
def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)
    form = ArticleForm(request.POST or None, request.FILES or None, instance=article)
    if form.is_valid():
        form.save()
        messages.success(request, 'Artikel diperbarui.')
        return redirect(article)
    return render(request, 'content/form.html', {'form': form, 'heading': 'Edit artikel'})


@staff_required
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Artikel dihapus.')
        return redirect('content:article_list')
    return render(request, 'content/confirm_delete.html', {'object': article})


def gallery(request):
    photos = GalleryPhoto.objects.order_by('place', '-uploaded_at')
    return render(request, 'content/gallery.html', {'photos': photos})


@staff_required
def photo_upload(request):
    form = GalleryPhotoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        data = form.cleaned_data
        for image in data['images']:
            GalleryPhoto.objects.create(
                place=data['place'], title=data['title'],
                image=image)
        messages.success(request, f"{len(data['images'])} foto diunggah.")
        return redirect('content:gallery')
    return render(request, 'content/form.html', {'form': form, 'heading': 'Unggah foto'})


@staff_required
def photo_delete(request, pk):
    photo = get_object_or_404(GalleryPhoto, pk=pk)
    if request.method == 'POST':
        photo.delete()
        messages.success(request, 'Foto dihapus.')
        return redirect('content:gallery')
    return render(request, 'content/confirm_delete.html', {'object': photo})
