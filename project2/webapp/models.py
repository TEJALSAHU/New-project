from django.db import models

# Create your models here.


class TableOne(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.CharField(max_length=100)
