from django.urls import path
from . import views

app_name = "destinations"

urlpatterns = [
    path("", views.destination_list, name="destination_list"),
    path("<int:pk>/", views.destination_detail, name="destination_detail"),
    path("tambah/", views.destination_create, name="destination_create"),
    path("<int:pk>/edit/", views.destination_update, name="destination_update"),
    path("<int:pk>/hapus/", views.destination_delete, name="destination_delete"),
]
