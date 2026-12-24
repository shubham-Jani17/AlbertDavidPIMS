from django.urls import path
from . import views

app_name = "distributors"
urlpatterns = [path("", views.index, name="index")]