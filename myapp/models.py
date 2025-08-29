from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Student(models.Model):
    StudentID = models.AutoField(primary_key=True)
    studentname = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=(("Male", "Male"), ("Female", "Female")))
    Dob = models.DateField()
    Phonenumber = models.CharField(max_length=15, unique=True)
    Email = models.EmailField(unique=True)

    def __str__(self):
        return self.studentname

class Product(models.Model):
    title = models.CharField(max_length=120)
    content = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=15, decimal_places=2, default=99.99)
    
    def __str__(self):
        return self.title