from django.contrib import admin
from django.utils.html import format_html
from Shop.models import  Setting, Slider , Collection, Image, Category, Products, Social,Page, NavCollection, Transporteur, Order, OrderDetail, Method

# pour le ckeditor dans le admin 
from django.db import models 
from ckeditor.widgets import CKEditorWidget

# Register your models here.

class ListSlider(admin.ModelAdmin):
    list_display=('titre','description','button_text','button_link','display_image')

    def display_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'

class ListCollection(admin.ModelAdmin):
    list_display=('titre','description','button_text','button_link','display_image')

    def display_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'

# Pour nav collections 

class ListNavCollection(admin.ModelAdmin):
    list_display=('titre','description','button_text','button_link','display_image')

    def display_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'

# Pour les categories
class ListCategory(admin.ModelAdmin):
    list_display=('name','description','display_image','is_mega')
    list_editable=('is_mega',)

    def display_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'
    exclude = ('slug',)  # permet de ne pas afficher le champs slug dans le tableau d'affichage

# pour pouvoir afficher le champ image pour les produits 
class ImageInline(admin.TabularInline):
    model=Image
    extra=3

# Pour les Products
class ListProducts(admin.ModelAdmin):
    inlines=[ImageInline]
    list_display=('id','name','stock','regular_price','is_best_seller','is_featured','is_new_arrival','is_special_offer','display_image')
    list_per_page =10
    list_max_show_all=100
    list_editable=('is_best_seller','is_featured','is_new_arrival','is_special_offer',)
    search_fields=('name',)

    def display_image(self, obj):
        first_image=obj.images.first()
        if not first_image:
            return ' ' 
        return format_html(f'<img src="{first_image.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'    
    exclude = ('slug',)
    #pour afficher le ckeditor dans le champ de text qu'il trouvera
    formfield_overrides = {
        models.TextField : {'widget': CKEditorWidget }
    }


# Pour les categories
class SettingAdmin(admin.ModelAdmin):
    list_display=('id','name','display_logo','current','street','city')
    list_display_links=('name',)

    def display_logo(self, obj):
        return format_html(f'<img src="{obj.logo.url}" width="100px" heitgh="50px" />')
    
    display_logo.short_description='Logo'

class SocialAdmin(admin.ModelAdmin):
    list_display=('id','name','icon','link')
    list_display_links=('name',)

class PageAdmin(admin.ModelAdmin):
    list_display=('name','is_head','is_foot','is_checkout')
    list_display_links=('name',)
    list_editable=('is_head','is_foot','is_checkout',)

    #pour afficher le ckeditor dans le champ de text qu'il trouvera
    formfield_overrides = {
        models.TextField : {'widget': CKEditorWidget }
    }

 # pour les transporteur
class ListTransporteur(admin.ModelAdmin):
    list_display=('name','lastname','phone','price','display_image')

    def display_image(self, obj):
        return format_html(f'<img src="{obj.image.url}" width="100px" heitgh="50px" />')
    
    display_image.short_description='Image'
    
    #pour afficher le ckeditor dans le champ de text qu'il trouvera
    formfield_overrides = {
        models.TextField : {'widget': CKEditorWidget }
    }

class ListOrder(admin.ModelAdmin):
    list_display=('client_name','billing_address','order_cost_ttc','taxe','is_paid','payement_method','chipping_address')
    
class ListOrderDetail(admin.ModelAdmin):
    list_display=('product_name','quantity','sub_total_ht','solde_price','taxe','sub_total_ttc','order')

class MethodAdmin(admin.ModelAdmin):
    list_display=('name','description','is_avaible','display_image',)
    list_editable=('is_avaible',)
    list_display_links=('name',)
    search_fields=('created_at','name',)
    
    def display_image(self, obj):
        first_image= obj.logo 
        if not first_image:
            return ''
        return format_html(f"<img src={first_image.url} width=40px heitgh=40px />")
    display_image.short_description='Logo'
    
admin.site.register(Slider,ListSlider)
admin.site.register(Collection, ListCollection)
admin.site.register(Category, ListCategory)
admin.site.register(Products,ListProducts)
admin.site.register(Image)
admin.site.register(Setting,SettingAdmin)
admin.site.register(Social,SocialAdmin)
admin.site.register(Page,PageAdmin)
admin.site.register(NavCollection, ListNavCollection)
admin.site.register(Transporteur, ListTransporteur)
admin.site.register(Order, ListOrder)
admin.site.register(OrderDetail, ListOrderDetail)
admin.site.register(Method, MethodAdmin)