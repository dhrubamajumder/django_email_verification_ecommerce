from django.shortcuts import render, get_object_or_404, redirect, HttpResponse
from .models import Product, Category, Order, OrderItem
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    products = Product.objects.all()
    return render(request, "shop/home.html")


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    cart = request.session.get('cart', {})
    product_qty = cart.get(str(product.id), 0) 

    return render(request, 'shop/product_detail.html', {'product': product,'product_qty': product_qty,})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        try:
            quantity = int(request.POST.get("quantity", 1))
            if quantity < 1:
                quantity = 1
        except ValueError:
            quantity = 1
    else:
        quantity = 1

    # present order find
    order, created = Order.objects.get_or_create(user=request.user, is_paid=False)
    order_item, item_created = OrderItem.objects.get_or_create(order=order, product=product)

    # new quantity 
    new_quantity = order_item.quantity + quantity if not item_created else quantity

    #  stock check 
    if new_quantity > product.stock:
        new_quantity = product.stock   

    #  quantity save 
    order_item.quantity = new_quantity
    order_item.save()
    return redirect("cart")


@login_required
def cart(request):
    order = Order.objects.filter(user=request.user, is_paid=False).first()
    if order:
        for item in order.items.all():
            if item.quantity >= item.product.stock:
                item.save()
    return render(request, "shop/cart.html", {"order": order})


@login_required
def checkout(request):
    order = Order.objects.filter(user=request.user, is_paid=False).first()
    if order and request.method == "POST":
        # Stock update
        for item in order.items.all():
            product = item.product
            if item.quantity > product.stock:
                item.quantity = product.stock
            product.stock -= item.quantity
            product.save()
        # Order paid mark
        order.is_paid = True
        order.save()
        # Cart clear
        order.items.all().delete()
        messages.success(request, "Payment Successful! Your order has been placed.")
        return redirect("home")

    return render(request, "shop/checkout.html", {"order": order})



@login_required
def update_cart(request, item_id, action):
    item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__is_paid=False)
    if action == "increase":
        item.quantity += 1
        item.save()
    elif action == "decrease":
        item.quantity -= 1
        if item.quantity <= 0:
            item.delete()
        else:
            item.save()
    return redirect("cart")


def payment_success(request):
    return HttpResponse('Payment Successful!')


def remove_from_cart(request, item_id):
    item = get_object_or_404(OrderItem, id=item_id)
    order = item.order
    item.delete()   
    if not order.items.exists():
        order.delete()
    return redirect('cart')

def about_view(request):
    return render(request, 'shop/about.html')