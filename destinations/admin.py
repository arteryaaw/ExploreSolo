
from django.contrib import admin
from .models import Category, Destination


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "location",
        "ticket_price",
        "created_by",
        "created_at",
    )
    list_filter = ("category", "created_at")
    search_fields = ("name", "location", "description")
    readonly_fields = ("created_at", "updated_at")
