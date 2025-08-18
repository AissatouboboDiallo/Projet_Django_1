from django.shortcuts import render, redirect ,get_object_or_404
from django.contrib import messages
from  Shop.models.Transporteur import Transporteur
from  Shop.forms.AddressFormShop import AddressFormShop
from Accounts.forms.UserLoginForm import UserLoginForm
from django.contrib.auth  import  authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.models import User
import random
import string
from Shop.services.cart_service import CartService
from Shop.services.payment_service import StripeService
from Shop.models.Order import Order
from Shop.models.OrderDetail import OrderDetail
from Dashboard.models.Address import Address
from django.db import transaction



def checkout_index(request):
    user=request.user
    content={}
    content['transporteurs']=Transporteur.objects.all()
    content['form_address']= AddressFormShop()
    content['ready_to_pay'] = False
    
    # Code d'affichage de l'addresse de billing selectionner
    content['address_billing_select'] = request.GET.get('address_billing', '')
    if 'address_billing' in request.GET and request.GET.get('address_billing') !='':
        content['address_billing_select']= int (request.GET.get('address_billing'))
        request.session['address_billing_select']= int (content['address_billing_select'])
        
    # Code d'affichage de l'addresse de shipping selectionner  
    content['address_shipping_select'] = request.GET.get('address_shipping','' )
    if 'address_shipping' in request.GET and request.GET.get('address_shipping') !='':
        content['address_shipping_select']= int (request.GET.get('address_shipping'))
     
     # Code d'activation du button de payement 
    if content['address_shipping_select'] and  content['address_shipping_select'] != False:
           content['ready_to_pay'] = bool(content['address_billing_select'] ) and bool(content['address_shipping_select'])
    else:
           content['ready_to_pay'] = bool(content['address_billing_select'] ) 
    
    if content['ready_to_pay']:
        if content['address_shipping_select'] and  content['address_shipping_select'] != False:
            address_shipping = Address.objects.filter(id=content['address_shipping_select']).first()
            address_shipping= Address.getAddress(address_shipping)
                        
            address_billing = Address.objects.filter(id=content['address_billing_select']).first()
            address_billing= Address.getAddress(address_billing)
            create_order(request,address_billing,address_shipping )
        else:
            address_billing = Address.objects.filter(id=content['address_billing_select']).first()
            address_billing= Address.getAddress(address_billing)
            address_shipping= None 
            create_order(request,address_billing,address_shipping )
        
           
    if request.method =="POST":
                
        # Verifier si l'utilisateur est connecté 
        if not user.is_authenticated:
            email=request.POST.get('email')
            existe_user= User.objects.filter(email=email).first()
            if existe_user:
                login(request, existe_user)
                user=existe_user   
                messages.success(request, "Vous êtes connectez 👌 ")
            else:
                new_user=User()
                new_user.email= request.POST.get('email')
                new_user.username= request.POST.get('email').split('@')[0]
                new_user.password=''.join(random.choices(string.ascii_letters + string.digits , k=8)) 
                new_user.save()
                login(request, new_user)
                user=new_user     
        
        
        content['form_address']= AddressFormShop(request.POST)
        if content['form_address'].is_valid():
            address_shipping = content['form_address'].save(commit= False)
            address_shipping.author=user
            address_shipping.save()
            messages.success(request, "Addresse ajouter avec success")
            return redirect('shop:checkout_index')
        
    # PAIEMENT 
    paiementMethod1 = StripeService() 
    content['public_key'] = paiementMethod1.get_public_key()  
    return render(request, 'shop/checkout.html', content)

def login_checkout(request): # LA VUE DE LA FONCTION FECTH DU JAVASCRIPT
    if request.method =='POST':
            username=request.POST.get('email')
            password=request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user) # Connecte l'utilisateur 
                messages.success(request,"Vous êtes connectez ! ")
                return JsonResponse({'isSuccess':True,'message': 'Connecter avec success 👌'})
            else:
                return JsonResponse({'isSuccess':False,'message': ' les données fournies sont invalides ❌'})

    return JsonResponse({'isSuccess':False,'message': 'Erreur de connexion ! '})

def create_order(request, address_billing, address_shipping=None):
                 
    cart= CartService.get_cart_details(request)
    user=request.user 
    order = Order()
    order.client_name=user.username 
    order.billing_address= address_billing
    order.chipping_address= address_shipping or address_billing
    order.quantity= cart['cart_count']
    order.taxe= cart['taxe_amount']
    order.order_cost= cart['sub_total_ht']
    order.order_cost_ttc= cart['sub_total_with_shipping']
    order.carrier_name= cart['carrier_name']
    order.carrier_price= cart['carrier_price']
    
    order.payement_method= 'Stripe' 
     
    order.save()
    
    with transaction.atomic():
        for item in cart['items']: 
            order_detail= OrderDetail()
            order_detail.product_name=item.get('product').get('name')
            order_detail.product_description=item.get('product').get('description')
            order_detail.quantity= item.get('quantity')
            order_detail.solde_price= item.get('product').get('solde_price')
            order_detail.regular_price= item.get('product').get('regular_price')
            order_detail.taxe= item.get('taxe_amount')
            order_detail.sub_total_ht= item.get('sub_total_ht')
            order_detail.sub_total_ttc= item.get('sub_total_ttc')
            order_detail.order=order
            order_detail.save()
    
    return order.id
    