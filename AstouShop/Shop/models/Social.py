from django.db import models

class Social(models.Model):
    name= models.CharField(max_length=60, blank=True)
    icon= models.CharField(max_length=120, blank=True)
    link= models.CharField(max_length=255, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)