from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from students.models import Student  
from subjects.models import Subject
# Create your models here.
# question_text = models.CharField(max_length=200)
#     pub_date = models.DateTimeField("date published")
class Grade(models.Model):
    grade = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(100)])
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)