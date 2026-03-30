from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Subject
from .serializers import SubjectSerializer
from rest_framework.pagination import PageNumberPagination
# Create your views here.

class SubjectList(APIView):
    def get_object(self, pk):
        try:
            return Subject.objects.get(pk=pk)
        except Subject.DoesNotExist:
            return None
        
    def get(self,request,format=None):
        subjects = Subject.objects.all()
        paginator = PageNumberPagination()
        result_page = paginator.paginate_queryset(subjects, request) 
        serializer = SubjectSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    

    def post(self,request,format=None):
        serializer = SubjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk, format=None):
        subject = self.get_object(pk)
        if(subject):
            serializer = SubjectSerializer(subject, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk, format=None):
        subject = self.get_object(pk)
        if(subject):
            serializer = SubjectSerializer(subject, data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(status=status.HTTP_404_NOT_FOUND)
        

    def delete(self, request, pk, format=None):
        subject = self.get_object(pk)
        if(subject):
            subject.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)










# def subjects(request):
#     if not request.session.get('user_id'):
#       return redirect('login')
#     subjects = Subject.objects.all()
#     if request.method == "GET":
#         return render(request,"subjects.html",{"subjects":subjects})
#     elif request.method == "POST":
#         name = request.POST.get("name")
#         try:
#             subject = Subject.objects.create(name= name)
#         except IntegrityError:
#             return render(request, "subjects.html", {"status": "fail",'msg':f"This subject already exsist","subjects": subjects})
#         return render(request, "subjects.html", {"status":"success",'msg':f"Subject {subject.name} was created successfully!","subjects": subjects})

# def subject_delete(request, id):
#         if not request.session.get('user_id'):
#             return redirect('login')
#         subject = Subject.objects.get(id=id)
#         subject.delete()
#         return redirect("subjects")