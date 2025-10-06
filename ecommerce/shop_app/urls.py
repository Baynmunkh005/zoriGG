
from django.urls import path
from . import views
from django.shortcuts import render, get_object_or_404
from .models import Product

def index(request):
    return render(request, "index.html")

def store(request):
    products = Product.objects.all()
    return render(request, "store.html", {"products": products})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, "product-detail.html", {"product": product})

def cart(request):
    return render(request, "cart.html")

def dashboard(request):
    return render(request, "dashboard.html")

def order_complete(request):
    return render(request, "order_complete.html")

def register(request):
    return render(request, "register.html")

def signin(request):
    return render(request, "signin.html")

def search_result(request):
    return render(request, "search-result.html")

urlpatterns = [
    path('store/', views.store, name='store'),
]

urlpatterns = [
    path('', views.index, name='index'),
    path('store/', views.store, name='store'),
    path('product/<int:id>/', views.product_detail, name='product-detail'),
    path('cart/', views.cart, name='cart'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('order-complete/', views.order_complete, name='order-complete'),
    path('register/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('search/', views.search_result, name='search-result'),
]
