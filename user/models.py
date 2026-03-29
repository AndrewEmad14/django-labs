from django.db import models


gender_choices = [("male", "Male"), ("female", "Female")]
# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    created_at =models.DateTimeField(auto_now_add=True)
    website = models.URLField(blank=True, null=True)
    gender= models.CharField(max_length=6, choices=gender_choices)
    def __str__(self):
        return self.name