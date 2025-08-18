from django.shortcuts import render, redirect 
from django.contrib import messages
from  Shop.models.Transporteur import Transporteur
from  Shop.forms.AddressFormShop import AddressFormShop

def checkout_index(request):
    user=request.user
    content={}
    content['transporteurs']=Transporteur.objects.all()
    content['form_address']= AddressFormShop()
    if request.method =="POST":
       content['form_address']= AddressFormShop(request.POST)
       address_shipping = content['form_address'].save(commit= False)
       address_shipping.author=user
       address_shipping.save()
       messages.success(request, "Addresse ajouter avec success")
       return redirect('shop:checkout_index') 

    return render(request, 'shop/checkout.html', content)