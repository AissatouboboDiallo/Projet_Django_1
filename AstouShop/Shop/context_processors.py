from Shop.models.Setting import Setting
from Shop.models.Category import Category
from Shop.models.Social import Social
from Shop.models.Page import Page
from Shop.models.Category import Category
from Shop.models.NavCollection import NavCollection
from Shop.services.cart_service import CartService

def site_settings(request):
    site_settings = Setting.objects.first()
    site_category= Category.objects.all()
    site_social= Social.objects.all()
    head_pages= Page.objects.filter(is_head=True)
    foot_pages= Page.objects.filter(is_foot=True)
    site_mega_category= Category.objects.filter(is_mega=True)[:4]
    site_nav_collection= NavCollection.objects.all()[:3]
    cart = CartService.get_cart_details(request)

    # Renvoit les nav collections au niveau des megas menus
    my_navcollection= []
    for item in site_nav_collection:
        my_navcollection.append({
            'title': item.titre,
            'description': item.description,
            'link': item.button_link,
            'text': item.button_text,
            'image': item.image.url,
        })

   # renvoit des les mega_category 

    mega_category= []
    for categori in site_mega_category:
        list_products_categori= []
        products = categori.produits.all()[:4] # Recupere 4 produits d'une categori donnée 
        for product in products:
            images=''
            if product.images.exists:
                images=product.images.first()
            list_products_categori.append({
                'name': product.name,
                'slug': product.slug,
                'image': images.image.url
            })
        mega_category.append({
            'name': categori.name,
            'products': list_products_categori
        })
    # Renvoit les liens des reseaux sociaux

    my_social= []
    for item in site_social:
        my_social.append({
            'name': item.name,
            'icon': item.icon,
            'link': item.link
        })

    # renvoit des head pages 
    my_head_pages= []
    for item in head_pages:
        my_head_pages.append({
            'name': item.name,
            'slug': item.slug,
          
        })

    # renvoit des foot  pages 

    my_foot_pages= []
    for item in foot_pages:
        my_foot_pages.append({
            'name': item.name,
            'slug': item.slug,
        })
     
     # la variable de retour context 
    context = {
        'name': site_settings.name,
        'description': site_settings.description,
        'email': site_settings.email,
        'phone': site_settings.phone,
        'current': site_settings.current,
        'street': site_settings.street,
        'city': site_settings.city,
        'state': site_settings.state,
        'code_postal': site_settings.code_postal,
        'copyright': site_settings.copyright,
        'social': my_social,
        'head_pages':my_head_pages,
        'foot_pages':my_foot_pages,
        'mega_category': mega_category,
        'nav_collection':my_navcollection,
        'panier': cart,
    }

    # Qui renvoit les category 
    
    content={}
    for categori in site_category:
        content[categori.id]=categori.name   
   
    
    request.session.update(context)

    return {"context": context,
            "category": content,
            }