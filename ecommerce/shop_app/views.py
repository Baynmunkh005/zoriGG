from django.shortcuts import redirect, get_object_or_404
from .models import Product, Cart, CartItem
from django.shortcuts import render
from .models import Product  # хэрвээ бүтээгдэхүүн model байгаа бол
def add_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    # session-д cart үүсгэх эсвэл авах
    cart_id = request.session.get('cart_id', None)
    if cart_id:
        cart = Cart.objects.get(id=cart_id)
    else:
        cart = Cart.objects.create()
        request.session['cart_id'] = cart.id

    # CartItem нэмэх эсвэл quantity нэмэгдүүлэх
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')
def store(request):
    products = Product.objects.all()
    return render(request, 'store.html', {'products': products})

def index(request):
    return render(request, "index.html")

def store(request):
    return render(request, "store.html")

def product_detail(request):
    return render(request, "product-detail.html")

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
