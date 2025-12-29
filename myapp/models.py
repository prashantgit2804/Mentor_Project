from django.db import models

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    mno = models.BigIntegerField(unique=True)
    password = models.CharField(max_length=20)
    profile = models.ImageField(default="")
    usertype = models.CharField(default="manager", max_length=100)
    
    def __str__(self):
        return f"{self.name}"
    

class Courses(models.Model):
    cname = models.CharField(max_length=80)
    cprice = models.IntegerField()
    desc = models.TextField()
    cimage = models.ImageField(default="")
    duration = models.IntegerField()
    tname = models.CharField(max_length=40)
    texp = models.IntegerField()

    def __str__(self):
        return f"{self.cname}"
    
