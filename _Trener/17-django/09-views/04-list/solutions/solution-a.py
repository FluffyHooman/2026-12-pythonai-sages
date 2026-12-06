from django.shortcuts import render
from shop.models import Product


def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'shop/product-list.html', {
        'products': products,
    })