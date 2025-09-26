from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="petition.index"),
    path("create_petition", views.create_petition, name="petition.create_petition"),
    path("create_like/<int:id>", views.create_like, name="petition.create_like"),
]
