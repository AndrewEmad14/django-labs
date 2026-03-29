from django.urls import path

from . import views

urlpatterns = [
    path("", views.grades, name="grades"),
    path("grades_search/", views.grades_search, name="grades_search"),
    path("grade_delete/<int:id>", views.grade_delete, name="grade_delete"),
]