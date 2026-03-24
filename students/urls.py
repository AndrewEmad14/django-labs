from django.urls import path

from . import views

urlpatterns = [
    path("", views.students, name="students"),
    path("student_delete/<int:id>", views.student_delete, name="student_delete"),
]