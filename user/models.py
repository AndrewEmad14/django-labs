from django.db import models
from django.contrib.auth.models import AbstractUser

gender_choices = [("male", "Male"), ("female", "Female")]
# Create your models here.
class User(AbstractUser):
    email = models.EmailField(unique=True)
    created_at =models.DateTimeField(auto_now_add=True)
    website = models.URLField(blank=True, null=True)
    gender= models.CharField(max_length=6, choices=gender_choices)



    def __str__(self):
        return self.first_name + self.last_name