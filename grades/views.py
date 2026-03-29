from django.shortcuts import render,redirect
from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError

from .models import Grade   
from  .models import Subject
from .models import Student

# double underscore to access private variables
# Create your views here.
def grades(request):
    if not request.session.get('user_id'):
        return redirect('login')
    
    grades = Grade.objects.select_related('student','subject').values('id','grade', 'student__name', 'subject__name')
    if request.method == "GET":
        grades = Grade.objects.select_related('student','subject').values('id','grade', 'student__name', 'subject__name')
     
        return render(request,"grades.html",{"grades":grades})
    elif request.method == "POST":
        grade = request.POST.get("grade")
        student_id = request.POST.get("student_id")
        subject_id = request.POST.get("subject_id")
        try:
            student = Student.objects.get(id=student_id)
            
        except ObjectDoesNotExist:
            return render(request, "grades.html", {"status": "fail",'msg':f"Student  id is not found !","grades":grades})
        try:
            subject = Subject.objects.get(id=subject_id)
        except ObjectDoesNotExist:
            return render(request, "grades.html", {"status": "fail",'msg':f"subject  id is not found !","grades":grades})
        try:
            grade = Grade.objects.create(grade=grade,student=student,subject=subject)
        except IntegrityError:
            return render(request, "grades.html", {"status": "fail",'msg':f"This student already has a grade for this subject!","grades":grades})

        

        
        return render(request,"grades.html",{"status":"success",'msg':f"Grade was created sccuessfully","grades":grades})


def grade_delete(request,id):
    if not request.session.get('user_id'):
        return redirect('login')
    
    grade= Grade.objects.get(id=id)
    grade.delete()
    return redirect("grades")


def grades_search(request):
    if not request.session.get('user_id'):
        return redirect('login')
    
    name=request.GET.get('student_name', '') 
    grade = Grade.objects.filter(student__name__icontains = name).select_related('student','subject').values('id','grade', 'student__name', 'subject__name')

    return render(request,"grades.html",{"status":"success",'msg':f"Grade was created sccuessfully","grades":grade})