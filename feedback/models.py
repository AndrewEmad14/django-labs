from django.db import models
from django.core.validators import MaxLengthValidator

# Create your models here.
class FeedBack(models.Model):
  email = models.EmailField()
  message = models.TextField(max_length=400)
