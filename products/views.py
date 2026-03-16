from django.shortcuts import render

from .models import Products


def products_list(request):
    products = Products.objects.all()
    return render(request, 'products.html', context={'products':products})

