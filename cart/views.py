from django.shortcuts import render, redirect, get_object_or_404
from store.models import Product
from orders.models import Order, OrderItem

def cart_add(request, product_id):
    cart = request.session.get("cart", {})
    product_id = str(product_id)
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    request.session["cart"] = cart

    return redirect("cart")

def cart_detail(request):
    cart = request.session.get("cart", {})
    products = []
    total = 0
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        products.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal
        })

    return render(
        request,
        "cart/cart.html",
        {
            "products": products,
            "total": total
        }
    )
    
from django.shortcuts import redirect

def cart_remove(request, product_id):

    cart = request.session.get("cart", {})

    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session["cart"] = cart

    return redirect("cart")


def cart_increase(request, product_id):

    cart = request.session.get("cart", {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1

    request.session["cart"] = cart

    return redirect("cart")


def cart_decrease(request, product_id):

    cart = request.session.get("cart", {})

    product_id = str(product_id)

    if product_id in cart:

        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    request.session["cart"] = cart

    return redirect("cart")

def checkout(request):

    cart = request.session.get("cart", {})

    if len(cart) == 0:
        return redirect("cart")

    if request.method == "POST":

        fullname = request.POST["fullname"]
        phone = request.POST["phone"]
        address = request.POST["address"]

        total = 0

        for product_id, quantity in cart.items():

            product = Product.objects.get(id=product_id)

            total += product.price * quantity

        order = Order.objects.create(
            fullname=fullname,
            phone=phone,
            address=address,
            total=total
        )

        for product_id, quantity in cart.items():

            product = Product.objects.get(id=product_id)

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

        request.session["cart"] = {}

        return redirect("home")

    return render(request, "cart/checkout.html")