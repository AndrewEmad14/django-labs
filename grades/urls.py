from django.urls import path

from . import views

urlpatterns = [
    path("", views.grades, name="grades"),
    path("<int:pk>/", views.grade_detail),
]