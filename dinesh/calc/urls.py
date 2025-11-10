# from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('add', views.addition, name='addition'),
    path('', views.index, name='index'),
]