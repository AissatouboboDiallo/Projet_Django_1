from django.db import models

class Method(models.Model):
    name=models.CharField(max_length=25, null=False, blank=True)
    description=models.CharField(max_length=255, null=False, blank=True)
    more_description=models.TextField(null=True, blank=True)
    logo= models.ImageField(upload_to="paiement_method/%Y/%m/%d", blank=True)
    test_public_key=models.CharField(max_length=255, null=False, blank=True)
    test_private_key=models.CharField(max_length=255, null=False, blank=True)
    prod_public_key=models.CharField(max_length=255, null=True, blank=True)
    prod_private_key=models.CharField(max_length=255, null=True, blank=True)
    is_avaible=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f" {self.name} -  {self.description}"

    class Meta:
        db_table = ''
        managed = True
        verbose_name = 'Methode'
        verbose_name_plural = 'Methodes'