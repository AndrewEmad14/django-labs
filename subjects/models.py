from django.db import models
from students.models import Student
# Create your models here.
class Subject(models.Model):
  name = models.CharField(max_length=200)
  student = models.ForeignKey(Student, on_delete=models.CASCADE)
  created_at = models.DateTimeField(auto_now_add=True)