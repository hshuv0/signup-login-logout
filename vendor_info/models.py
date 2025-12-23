from django.db import models

# Create your models here.

class Vendor(models.Model):
    name=models.CharField(max_length=100)
    shop_type=models.CharField(max_length=100)
    contact=models.IntegerField(max_length=11)
    image=models.ImageField(upload_to='vendor_info/', null=True, blank=True)

def __str__(self):
    return self.name