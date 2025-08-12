from django.shortcuts import render, redirect, get_object_or_404
from Shop.models.Products import Products
from Shop.services.cart_service import CartService

def cart_index(request):
    cart = CartService.get_cart_details(request)
    if not cart:
        return redirect('shop:home')
    return render(request,'shop/cart.html', {'cart':cart})

def add_cart(request,product_id):
    CartService.add_to_cart(request,product_id,1)   
    return redirect("shop:cart_index" )

def cart_remove(request,product_id, quantity):
    CartService.remove_from_cart(request, product_id,quantity)
    return redirect("shop:cart_index")