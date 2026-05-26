from django.db import models

# Create your models here.

class product(models.model):
    name=models.CharField(max_length=250)
    price=models.IntegerField()
