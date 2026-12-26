
from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Destination(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="destinations",
    )
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(
        upload_to="destinations/",
        blank=True,
        null=True
    )
    ticket_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )
    opening_hours = models.CharField(max_length=100, blank=True)

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="destinations"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name
