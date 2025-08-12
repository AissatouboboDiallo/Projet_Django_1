from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name=models.CharField(max_length=60, null=False)
    description=models.CharField(max_length=255, null=False)
    slug=models.SlugField(max_length=255, null=False)
    is_mega=models.BooleanField(default=False)
    image=models.ImageField(upload_to="category/%Y/%m/%d", null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name ='Category'
        verbose_name_plural='Categories'
    
    def save(self, *args, **kwargs):
        if not self.slug:
           self.slug=slugify(self.name)
        super().save( *args, **kwargs)
        
    def __str__(self):
        return self.name