
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DestinationForm
from .models import Category, Destination


def destination_list(request):
    destinations = Destination.objects.select_related(
        "category", "created_by"
    ).all()
    categories = Category.objects.all()

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()

    if query:
        destinations = destinations.filter(
            Q(name__icontains=query)
            | Q(location__icontains=query)
            | Q(description__icontains=query)
        )

    if category_id:
        destinations = destinations.filter(category_id=category_id)

    return render(
        request,
        "destinations/destination_list.html",
        {
            "destinations": destinations,
            "categories": categories,
            "query": query,
            "selected_category": category_id,
        },
    )


def destination_detail(request, pk):
    destination = get_object_or_404(
        Destination.objects.select_related("category", "created_by"),
        pk=pk,
    )

    return render(
        request,
        "destinations/destination_detail.html",
        {"destination": destination},
    )


@login_required
def destination_create(request):
    if request.method == "POST":
        form = DestinationForm(request.POST, request.FILES)

        if form.is_valid():
            destination = form.save(commit=False)
            destination.created_by = request.user
            destination.save()

            messages.success(request, "Destinasi berhasil ditambahkan.")
            return redirect(
                "destinations:destination_detail",
                pk=destination.pk,
            )
    else:
        form = DestinationForm()

    return render(
        request,
        "destinations/destination_form.html",
        {"form": form, "page_title": "Tambah Destinasi"},
    )


@login_required
def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)

    if not (
        request.user.is_superuser
        or destination.created_by_id == request.user.id
    ):
        messages.error(request, "Kamu tidak memiliki izin mengedit destinasi ini.")
        return redirect(
            "destinations:destination_detail",
            pk=destination.pk,
        )

    if request.method == "POST":
        form = DestinationForm(
            request.POST,
            request.FILES,
            instance=destination,
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Destinasi berhasil diperbarui.")
            return redirect(
                "destinations:destination_detail",
                pk=destination.pk,
            )
    else:
        form = DestinationForm(instance=destination)

    return render(
        request,
        "destinations/destination_form.html",
        {
            "form": form,
            "page_title": "Edit Destinasi",
            "destination": destination,
        },
    )


@login_required
def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)

    if not (
        request.user.is_superuser
        or destination.created_by_id == request.user.id
    ):
        messages.error(request, "Kamu tidak memiliki izin menghapus destinasi ini.")
        return redirect(
            "destinations:destination_detail",
            pk=destination.pk,
        )

    if request.method == "POST":
        destination.delete()
        messages.success(request, "Destinasi berhasil dihapus.")
        return redirect("destinations:destination_list")

    return render(
        request,
        "destinations/destination_confirm_delete.html",
        {"destination": destination},
    )
