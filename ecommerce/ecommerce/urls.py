from django.contrib import admin
from django.urls import path
from shop_app import views  # shop app-ийг ашиглаж байгаа гэж үзэж байна

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),  # root URL-д index view холбож өглөө
    path('store/', views.store, name='store'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('order-complete/', views.order_complete, name='order_complete'),
    path('register/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('search/', views.search_result, name='search_result'),
    path('add_cart/', views.cart, name='add_cart'),
]
