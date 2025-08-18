from django.db import models
from django.contrib.auth.models import User

class Address(models.Model):
    
    #liste des choix de type d'adresses de livraison de l'utilisateur 
    
    ADDRESSES_CHOICES = [('billing', 'Billing'), ('shipping', 'Shipping')]
    
    name = models.CharField(max_length=255, null=False, blank=True)
    full_name = models.CharField(max_length=255, null=False, blank=True)
    street = models.CharField(max_length=255, null=False, blank=True)
    city = models.CharField(max_length=255, null=False, blank=True)
    state = models.CharField(max_length=255, null=False, blank=True)
    type = models.CharField(max_length=255, choices=ADDRESSES_CHOICES)
    code_postal = models.CharField(max_length=255, null=False, blank=True)
    more_details = models.TextField(max_length=255, null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    updated_at=models.DateTimeField(auto_now=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.street}, {self.city}, {self.state}, {self.code_postal}"
    
    def getAddress(self):
        address= [
            self.name, self.full_name, self.street, self.city, self.state, self.code_postal
        ]
        return address     