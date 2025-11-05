from django.db import models

# Create your models here.

class Employess(models.Model):
    name=models.CharField(max_length=50, null=True)
    place=models.CharField(max_length=50)
    phone=models.CharField(max_length=10)
    gender=models.CharField(max_length=10, null=True, choices=[('male', 'male'), ('female', 'female'), ('other', 'other')])
    salery=models.DecimalField(max_digits=12, decimal_places=2)