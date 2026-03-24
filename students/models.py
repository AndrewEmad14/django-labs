from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
# Create your models here.
# question_text = models.CharField(max_length=200)
#     pub_date = models.DateTimeField("date published")
class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField(validators=[MinValueValidator(22),MaxValueValidator(29)])
    email = models.EmailField()
    image = models.ImageField(upload_to='students/')
