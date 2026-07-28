from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("acerca-de/", views.about, name="about"),
    path("nuevo/", views.post_create, name="post_create"),
    path("<slug:slug>/editar/", views.post_update, name="post_update"),
    path("<slug:slug>/", views.post_detail, name="post_detail"),
]
