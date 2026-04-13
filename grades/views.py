
from django.core.exceptions import ObjectDoesNotExist
from django.db import IntegrityError
from rest_framework import status
from rest_framework.decorators import api_view
from .models import Grade   
from  .models import Subject
from .models import Student
from rest_framework.response import Response
from .serializers import GradeSerializer
from rest_framework.pagination import PageNumberPagination

# double underscore to access private variables
# Create your views here.
@api_view(['GET','POST'])
def grades(request):

    
    grades = Grade.objects.select_related('student','subject')
    if request.method == "GET":
        name=request.query_params.get('name') or ''
       
        grades = Grade.objects.filter(student__name__icontains = name).select_related('student','subject')
        paginator = PageNumberPagination()
        result_page = paginator.paginate_queryset(grades, request) 
        serializer = GradeSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)
    
    elif request.method == "POST":
        serializer = GradeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   
        

        

@api_view(['PATCH','PUT','DELETE'])
def grade_detail(request,pk):
        if request.method == "DELETE":
            grade= Grade.objects.filter(id=pk).first()
            if(grade):
                grade.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            return Response(status=status.HTTP_404_NOT_FOUND)
        elif request.method == "PUT":
            grade= Grade.objects.filter(id=pk).first()
            if(grade):
                serializer = GradeSerializer(grade,data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(status=status.HTTP_404_NOT_FOUND)
        elif request.method == "PATCH":
            grade= Grade.objects.filter(id=pk).first()
            if(grade):
                serializer = GradeSerializer(grade,data=request.data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(status=status.HTTP_404_NOT_FOUND)
