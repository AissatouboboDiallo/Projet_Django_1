from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from Shop.services.compare_service import CompareService

def compare_index(request):
    compare= CompareService.get_compared_products_details(request)
    if not compare:
        return redirect('shop:home')
    return render(request,'shop/compare.html', {
        'compare':compare
    })

def add_compare(request, product_id):
    CompareService.add_product_to_compare(request, product_id)
    return redirect('shop:compare_index')

def compare_remove(request, product_id):
    CompareService.remove_product_from_compare(request, product_id)
    return redirect('shop:compare_index')