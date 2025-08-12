from django.db import models
from Shop.models.Category import Category
from django.utils.text import slugify

class Products(models.Model):
    name=models.CharField(max_length=60, null=False)
    slug=models.SlugField(max_length=255, null=False)
    description=models.CharField(max_length=255, null=False)
    more_description=models.CharField(max_length=255, null=True)
    additional_infos=models.TextField(null=False)
    stock=models.IntegerField(null=False)
    solde_price=models.FloatField(null=False)
    regular_price=models.FloatField(null=False)
    brand=models.CharField(max_length=60, null=False)
    is_available=models.BooleanField(null=False)
    is_best_seller=models.BooleanField(null=False)
    is_new_arrival=models.BooleanField(null=False)
    is_featured=models.BooleanField(null=False)
    is_special_offer=models.BooleanField(null=False)
    category=models.ManyToManyField(Category, related_name='produits')
    updated_at=models.DateTimeField(auto_now=True)
    created_at=models.DateTimeField(auto_now_add=True)

    #Pour programmer le plusieurs et le singulier
    #  
    class Meta:
        verbose_name ='Product'
        verbose_name_plural='Products'
    
    # Pour programmer le slug

    def save(self, *args, **kwargs):
        if not self.slug:
           self.slug= slugify(self.name)
        super().save( *args, **kwargs)

    # pour le retour de la class sur en ligne de commande 
    def __str__(self):
        return self.name