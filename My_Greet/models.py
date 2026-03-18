from django.db import models
from django.utils import timezone

# Create your models here.

class Employees(models.Model):
    name = models.CharField(max_length=100)
    age =models.IntegerField()
    email = models.EmailField(unique=True)
    join_date = models.DateField(default=timezone.now)
    degree = models.BooleanField(default=True)
    profile_image = models.ImageField(upload_to='images/')
    resume = models.FileField(upload_to= 'resumes/')
    video = models.FileField(upload_to='videos/')

    
     