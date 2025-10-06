# store/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.store_home, name='store'),  # Энд name='store'
]
