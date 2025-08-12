from django.shortcuts import render, get_object_or_404
from Shop.models import Slider , Collection,Products, Setting, Page , Category
from django.core.paginator import Paginator, PageNotAnInteger,EmptyPage, InvalidPage


def index(request):
    content={}
    content['title']='AstouStore | E-commerce'
    content['logo']='AstouStore'
    content['sliders']=Slider.objects.all()
    content['product_arrival']=Products.objects.filter(is_new_arrival = True)
    content['product_sellers']=Products.objects.filter(is_best_seller = True)
    content['product_featured']=Products.objects.filter(is_featured = True)
    content['product_special']=Products.objects.filter(is_special_offer = True)
    content['setting']=Setting.objects.all()
    content['collections']=Collection.objects.all()

    return render(request, 'shop/index.html', content)

def display_page(request,slug):
    content={}

    content['title']='AstouStore | E-commerce'
    content['logo']='AstouStore' 
    content['page']=get_object_or_404(Page, slug=slug)

    return render(request, 'shop/page.html', content)

def detailProduct(request,slug):
    content={}

    content['title']='AstouStore | E-commerce'
    content['logo']='AstouStore' 
    content['product']=get_object_or_404(Products, slug=slug)

    return render(request, 'shop/detail_produit.html', content)

def shop(request):
    content={}

    content['title']='Shop | E-commerce'
    content['logo']='AstouStore' 
    
     #La pagination des données 
    try:        
        page=request.GET.get('page',1) # selectionner la page 1

        # Afficher les produits dans un grid ou une liste 
        
        content['display']=request.GET.get('display','grid') # pour le filtre de grid et de list        
        if 'display' in request.GET and request.GET['display']:
            content['display'] = request.GET['display']
            request.session['display']= content['display']

        # Afficher un nombre donnée de produit sur une page

        content['showing']=request.GET.get('showing',6)
        if 'showing' in request.GET and request.GET['showing'] !='':
            content['showing'] = request.GET['showing']
            request.session['showing']= content['showing']

        # Trier par prix 
        content['sort']=request.GET.get('sort','asc')
        if 'sort' in request.GET and request.GET['sort']:
            content['sort'] = request.GET['sort']
            request.session['sort']= content['sort']

        if content['sort'] =='asc':
         produits= Products.objects.order_by('solde_price')
        elif content['sort'] =='desc':
         produits= Products.objects.order_by('-solde_price')
        
        # Renvoit les produits d'une categori donnée par page

        content['categori_id']=request.GET.get('categori_id','all')  

        if content['categori_id'] and content['categori_id'] != 'all':
             content['categori_select'] = get_object_or_404(Category, id=content['categori_id']) 
             if content['categori_select']:
                 produits= content['categori_select'] .produits.all() 

        
        paginator= Paginator(produits, content['showing']) # signifie de recuperer le nombre de produits demander par page dans le champ "showing"


        
        content["products"]=paginator.page(page)
        content['category']= Category.objects.all()
    except PageNotAnInteger: # s'il renvoit un string au lieu d'un integer pour les numeros de page
        content["products"]=paginator.page(1)
    except EmptyPage: # s'il renvoit plus de page qu'il y en a dans la bd et que les pages en plus sont vides
        content["products"]=paginator.page(paginator.num_pages)
    except:
        print(" Erreur de recuperation")
    return render(request, 'shop/shop_list.html', content)