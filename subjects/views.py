from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from django.shortcuts import redirect, render
from .models import Subject
from .models import Student
# Create your views here.
def subjects(request):
    if not request.session.get('user_id'):
      return redirect('login')
    subjects = Subject.objects.all()
    if request.method == "GET":
        return render(request,"subjects.html",{"subjects":subjects})
    elif request.method == "POST":
        name = request.POST.get("name")
        try:
            subject = Subject.objects.create(name= name)
        except IntegrityError:
            return render(request, "subjects.html", {"status": "fail",'msg':f"This subject already exsist","subjects": subjects})
        return render(request, "subjects.html", {"status":"success",'msg':f"Subject {subject.name} was created successfully!","subjects": subjects})

def subject_delete(request, id):
        if not request.session.get('user_id'):
              return redirect('login')
        subject = Subject.objects.get(id=id)
        subject.delete()
        return redirect("subjects")