# shop/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, OrderItem
from .cart import Cart
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'shop/product_list.html', {'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'shop/product_details.html', {'product': product})

def add_to_cart(request, product_id):
    cart = Cart(request)
    cart.add(product_id, qty=1)
    messages.success(request, "Added to cart.")
    return redirect('shop:cart')

def remove_from_cart(request, product_id):
    cart = Cart(request)
    cart.remove(product_id)
    messages.success(request, "Removed from cart.")
    return redirect('shop:cart')

def cart_view(request):
    cart = Cart(request)
    return render(request, 'shop/cart.html', {'cart': cart})

@login_required
def checkout(request):
    cart = Cart(request)
    if request.method == 'POST' and cart.items():
      
        order = Order.objects.create(user=request.user, total=cart.total(), status='PLACED')
        for it in cart.items():
            OrderItem.objects.create(
                order=order,
                product=it['product'],
                quantity=it['quantity'],
                price=it['product'].price
            )
        cart.clear()
        messages.success(request, "Order placed successfully (simulated).")
        return redirect('shop:order_detail', order_id=order.id)

   
    has_items = bool(cart.items())
    return render(request, 'shop/checkout.html', {'cart': cart, 'has_items': has_items})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'shop/order_detail.html', {'order': order})
def home(request):
    user = request.user
    is_admin = user.is_authenticated and user.is_staff
    return render(request, 'shop/home.html', {'is_admin': is_admin, 'user': user})

    
@login_required
def order_list(request):
   
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'shop/order_list.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
   
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'shop/order_detail.html', {'order': order})