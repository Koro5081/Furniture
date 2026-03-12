from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order
def cart(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'core/cart.html', {
        'products': products
    })

def shop(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'core/shop.html', {
        'products': products
    })

def checkout(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'core/comments.html', {
        'products': products
    })