from django.db import models

class Setting(models.Model):
    name = models.CharField(max_length=60, null=False, blank=True)
    description = models.CharField(max_length=255,null=False, blank=True)
    current = models.CharField(max_length=4, null=False, blank=True)
    taxe_rate = models.FloatField(max_length=60, null=False, blank=True)
    logo = models.ImageField(upload_to="settings_images/%Y/%m/%d/", null=False, blank=True)
    street = models.CharField(max_length=60, null=False, blank=True)
    city = models.CharField(max_length=255, null=False, blank=True)
    code_postal = models.CharField(max_length=60, null=False, blank=True)
    state = models.CharField(max_length=255, null=False, blank=True)
    phone = models.CharField(max_length=100, null=False, blank=True)
    email = models.EmailField( null=True, blank=True)
    copyright = models.CharField(max_length=255, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)