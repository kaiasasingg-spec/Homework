from django.shortcuts import render
from .models import get_all, get_available


def product_list(request):
    context = {
        'title': 'Каталог усіх товарів',
        'products': get_all(),
    }
    return render(request, 'products/catalog.html', context)


def product_available(request):
    context = {
        'title': 'Товари в наявності',
        'products': get_available(),
    }
    return render(request, 'products/catalog.html', context)
