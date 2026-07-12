from django.shortcuts import render
from store.models import Category
from django.shortcuts import render, redirect
from store.models import Category, Product
from orders.models import Order

def dashboard(request):
    return render(request, 'dashboard/dashboard.html')


def category_list(request):

    categories = Category.objects.all()

    context = {
        'categories': categories
    }

    return render(request,
                  'dashboard/category/list.html',
                  context)
    
def category_add(request):

    if request.method == "POST":

        name = request.POST.get("name")
        slug = request.POST.get("slug")
        image = request.FILES.get("image")

        Category.objects.create(
            name=name,
            slug=slug,
            image=image
        )

        return redirect("category_list")

    return render(request, "dashboard/category/add.html")

def category_edit(request, id):

    category = Category.objects.get(id=id)

    if request.method == "POST":

        category.name = request.POST.get("name")
        category.slug = request.POST.get("slug")

        if request.FILES.get("image"):
            category.image = request.FILES.get("image")

        category.save()

        return redirect("category_list")

    return render(request,
                  "dashboard/category/edit.html",
                  {"category": category})
    
def category_delete(request, id):

    category = Category.objects.get(id=id)

    category.delete()

    return redirect('category_list')

def product_list(request):
    products = Product.objects.select_related("category").all()
    context = {
        "products": products
    }
    return render(
        request,
        "dashboard/product/list.html",
        context
    )
    
def product_add(request):

    categories = Category.objects.all()

    if request.method == "POST":

        Product.objects.create(
            category=Category.objects.get(id=request.POST["category"]),
            name=request.POST["name"],
            slug=request.POST["slug"],
            description=request.POST["description"],
            price=request.POST["price"],
            stock=request.POST["stock"],
            image=request.FILES.get("image"),
            is_available=True
        )

        return redirect("product_list")

    return render(
        request,
        "dashboard/product/add.html",
        {"categories": categories}
    )
    
def product_edit(request, id):

    product = Product.objects.get(id=id)
    categories = Category.objects.all()

    if request.method == "POST":

        product.name = request.POST.get("name")
        product.slug = request.POST.get("slug")
        product.category = Category.objects.get(
            id=request.POST.get("category")
        )

        product.description = request.POST.get("description")
        product.price = request.POST.get("price")
        product.stock = request.POST.get("stock")

        if request.FILES.get("image"):
            product.image = request.FILES.get("image")

        product.save()

        return redirect("product_list")

    return render(
        request,
        "dashboard/product/edit.html",
        {
            "product": product,
            "categories": categories
        }
    )
    
def product_delete(request, id):

    product = Product.objects.get(id=id)

    product.delete()

    return redirect("product_list")



def order_list(request):

    orders = Order.objects.all().order_by('-id')

    return render(
        request,
        'dashboard/order/list.html',
        {
            'orders': orders
        }
    )