from django.db import models
from Shop.models.Products import Products

class Image(models.Model):
    product_id = models.ForeignKey(Products, on_delete=models.CASCADE, related_name="images")
    image=models.ImageField(upload_to="product_image/%Y/%m/%d", null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
