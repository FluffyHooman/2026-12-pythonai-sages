# myproject/shop/api.py
from http import HTTPStatus
from django.views import View
from django.http import JsonResponse
from shop.models import Product

class ProductCreateAPI(View):
    ...

# myproject/urls.py
from django.urls import path

urlpatterns = [
    path('api/v1/shop/product', ProductCreateAPI.as_view()),
]