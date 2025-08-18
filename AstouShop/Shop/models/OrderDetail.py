from django.db import models
from Shop.models.Order import Order


class OrderDetail(models.Model):
    product_name=models.CharField(max_length=255)
    product_description=models.TextField()
    quantity= models.IntegerField()
    solde_price= models.IntegerField()
    regular_price= models.IntegerField()
    taxe= models.IntegerField()
    sub_total_ht= models.IntegerField()
    sub_total_ttc= models.IntegerField()
    order=models.ForeignKey(Order, on_delete= models.CASCADE, related_name='detail_order')
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f" Order Detail {self.id}  -   {self.product_name}"