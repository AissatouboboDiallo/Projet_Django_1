from django.db import models

class Transporteur(models.Model):
    name=models.CharField(max_length=60, null=False)
    lastname=models.CharField(max_length=60, null=False)
    details=models.TextField(max_length=255, null=False)
    price=models.FloatField(max_length=255, null=False)
    phone = models.CharField(max_length=100, null=False, blank=True)
    image=models.ImageField(upload_to="transporteurs_images/%Y/%m/%d", null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)

   
        
    def __str__(self):
        return f"{self.name} ({self.price}) $"