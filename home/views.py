from django.shortcuts import render
from django.db.models import Q
from store.models import Category, Product

def home(request):

    categories = Category.objects.all()

    products = Product.objects.all()

    keyword = request.GET.get("q")

    if keyword:
        products = products.filter(
            Q(name__icontains=keyword) |
            Q(description__icontains=keyword)
        )

    return render(request, "home/home.html", {
        "categories": categories,
        "products": products,
    })