from django.db import models

class Order(models.Model):
    client_name= models.CharField(max_length=255)
    billing_address= models.CharField(max_length=255)
    chipping_address= models.CharField(max_length=255)
    quantity= models.IntegerField()
    taxe= models.IntegerField()
    order_cost= models.IntegerField()
    order_cost_ttc= models.IntegerField()
    is_paid= models.BooleanField(default=False)
    carrier_name= models.CharField(max_length=255)
    carrier_price= models.IntegerField()
    payement_method= models.CharField(max_length=255)
    strip_payement_intent= models.CharField(max_length=255, null=True , blank= True)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Order {self.id} - {self.client_name}"