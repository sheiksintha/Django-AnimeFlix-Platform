from django.db import models
from django.contrib.auth.models import User

class Contact(models.Model):
    fullname=models.CharField(max_length=20)
    email=models.EmailField(max_length=20)
    sub=models.CharField(max_length=20)
    mes=models.CharField(max_length=20)

class Shows(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    img = models.ImageField(upload_to='images/', null=True, blank=True)
    name=models.CharField(max_length=40)
    genre=models.CharField(max_length=40)
