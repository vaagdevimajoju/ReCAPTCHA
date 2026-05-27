from django.db import models
from tinymce.models import HTMLField
class Studetails(models.Model):  # Capital S
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    def __str__(self):
         return self.username
class Productdetail(models.Model):
     image=models.ImageField(upload_to='', null=True)
     def __str__(self):
        return self.image.name 
class description(models.Model):
    description=HTMLField()