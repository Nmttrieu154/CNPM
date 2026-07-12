from django.shortcuts import render, redirect
from .forms import OrderForm
from .models import Order, OrderItem
from store.models import Product

def checkout(request):

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cart")

    if request.method == "POST":

        form = OrderForm(request.POST)

        if form.is_valid():

            order = form.save(commit=False)

            total = 0

            # tính tổng tiền
            for product_id, quantity in cart.items():

                product = Product.objects.get(id=product_id)

                total += product.price * quantity

            order.total = total

            order.save()

            # lưu chi tiết đơn hàng
            for product_id, quantity in cart.items():

                product = Product.objects.get(id=product_id)

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=product.price
                )

            # xóa giỏ hàng
            request.session["cart"] = {}

            return redirect("home")

    else:

        form = OrderForm()

    return render(request, "orders/checkout.html", {
        "form": form
    })