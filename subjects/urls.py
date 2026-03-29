from django.urls import path

from . import views

urlpatterns = [
    path("", views.subjects, name="subjects"),
    path("subject_delete/<int:id>", views.subject_delete, name="subject_delete"),
]