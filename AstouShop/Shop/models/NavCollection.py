from django.db import models

class NavCollection(models.Model):
    titre=models.CharField(max_length=60, null=False)
    description=models.CharField(max_length=255, null=False)
    button_text=models.CharField(max_length=60, null=False)
    button_link=models.CharField(max_length=255, null=False)
    image=models.ImageField(upload_to="nav_collections/%Y/%m/%d", null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
