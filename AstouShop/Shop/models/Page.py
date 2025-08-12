from django.db import models
from django.utils.text import slugify


class Page(models.Model):
    name=models.CharField(max_length=255, blank=True, null=False)
    content=models.TextField(blank=True, null=False)
    slug=models.SlugField(blank=True, null=False)
    is_head = models.BooleanField(blank=True, null=True)
    is_foot = models.BooleanField(blank=True, null=True)
    is_checkout = models.BooleanField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
           self.slug=slugify(self.name)
        super().save( *args, **kwargs)
        
    def __str__(self):
        return self.name