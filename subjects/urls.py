from django.urls import path

from . import views

urlpatterns = [
    path("", views.SubjectList.as_view(), name="subjects"),
    path("<int:pk>/", views.SubjectList.as_view()),

]