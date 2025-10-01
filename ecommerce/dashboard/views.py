from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test, login_required
from django.contrib import messages
from shop.models import Product, Order
from dashboard.forms import ProductForm


def staff_required(view_func):
    """
    Decorator requiring user to be logged in and a staff member.
    """
    decorated = login_required(user_passes_test(lambda u: u.is_staff)(view_func))
    return decorated


@staff_required
def index(request):
    """
    Dashboard home page.
    """
    return render(request, 'dashboard/index.html')


@staff_required
def product_list(request):
    """
    List all products.
    """
    products = Product.objects.all()
    return render(request, 'dashboard/product_list.html', {'products': products})


@staff_required
def product_add(request):
    """
    Add a new product using a form.
    """
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully.")
            return redirect('dashboard:product_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ProductForm()
    return render(request, 'dashboard/product_form.html', {'form': form})


@staff_required
def product_edit(request, pk):
    """
    Edit an existing product.
    """
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully.")
            return redirect('dashboard:product_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ProductForm(instance=product)
    return render(request, 'dashboard/product_form.html', {'form': form, 'product': product})


@staff_required
def product_delete(request, pk):
    """
    Delete a product safely, preventing deletion if referenced by order items.
    """
    product = get_object_or_404(Product, pk=pk)
    
    if product.orderitem_set.exists():
        messages.error(request, "Cannot delete product because it is linked to existing orders.")
        return redirect('dashboard:product_list')
    
    try:
        product.delete()
        messages.success(request, "Product deleted successfully.")
    except ProtectedError:
        messages.error(request, "Cannot delete product because it is linked to existing orders.")
    
    return redirect('dashboard:product_list')


@staff_required
def orders(request):
    """
    List all orders with related user details.
    """
    orders = Order.objects.select_related('user').order_by('-created_at')
    return render(request, 'dashboard/orders.html', {'orders': orders})


@staff_required
def order_detail(request, pk):
    """
    Show detailed information for a single order.
    """
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'dashboard/order_detail.html', {'order': order})

