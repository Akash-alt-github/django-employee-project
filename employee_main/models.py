from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length= 255)
    email = models.EmailField()
    designation = models.CharField(max_length= 255)
    salary = models.IntegerField()
    manager = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    active = models.BooleanField(default=True)

    