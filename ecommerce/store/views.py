from django.shortcuts import render
from .models import Product
from django.shortcuts import render, get_object_or_404
def store(request):
    products = Product.objects.all()  # бүх бүтээгдэхүүн
    return render(request, "store.html", {"products": products})
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    context = {'product': product}
    return render(request, 'store/product-detail.html', context)
