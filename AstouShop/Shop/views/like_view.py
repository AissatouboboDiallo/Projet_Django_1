from django.shortcuts import render, redirect
from Shop.services.wish_service import WishService

def like_index(request):
    like = WishService.get_wished_products_details(request)
    if not len(like):
        return redirect('shop:home')
    return render(request, 'shop/like.html', {'like':like})

def add_like(request,product_id):
    WishService.add_product_to_wish(request,product_id)
    return redirect('shop:like_index')

def like_remove(request,product_id):
    WishService.remove_product_from_wish(request,product_id)
    return redirect('shop:like_index')