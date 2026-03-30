from django.shortcuts import redirect, render
from .models import Student
from rest_framework import viewsets
from .serializers import StudentSerializer
# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer























# def students(request):
#   if not request.session.get('user_id'):
#         return redirect('login')
#   if request.method == "GET":
#     students = Student.objects.all()
#     return render(request,"students.html",{"students":students})
#   elif request.method == "POST":
#     name = request.POST.get("name")
#     age = request.POST.get("age")
#     email = request.POST.get("email")
#     image = request.FILES.get("image")
#     print(image)
#     student = Student.objects.create(name= name,age=age,email=email,image=image)
#     students = Student.objects.all()
#     return render(request, "students.html", {"students": students,'msg':f"Student {student.name} was created successfully!"})

# def student_delete(request, id):
#     if not request.session.get('user_id'):
#       return redirect('login')
#     student = Student.objects.get(id=id)
#     student.delete()
#     return redirect("students")

