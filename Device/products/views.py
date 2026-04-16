from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from .models import Product, Categories


def index(request):
    return render(request, 'products/index.html')


@login_required
def detail(request):
    # pass categories to the detail page so category cards are generated from DB
    categories = Categories.objects.all()
    return render(request, 'products/detail.html', {
        'categories': categories,
    })


@login_required
def software(request):
    return render(request, 'products/software.html')

@login_required
def products(request, category_id=None):
    """
    List products. If category_id is provided, filter products by category id.
    The products page intentionally does not show the category navigation (detail page has cards).
    """
    if category_id:
        products_list = Product.objects.filter(category__id=category_id)
    else:
        products_list = Product.objects.all()
    return render(request, 'products/products.html', {
        'products': products_list,
    })

def login_view(request):
    return render(request, 'User/sign-in.html')


@login_required
def cart(request):
    return render(request, 'products/cart.html')


@login_required
def get_product_details(request, product_id):
    """API endpoint to get product details as JSON"""
    product = get_object_or_404(Product, id=product_id)
    return JsonResponse({
        'id': product.id,
        'name': product.name,
        'price': str(product.price),
        'description': product.description,
        'quantity': product.quantity,
        'image': product.image,
        'category': product.category.name if product.category else '',
    })

