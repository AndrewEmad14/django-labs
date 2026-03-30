from django.urls import include, path
from rest_framework import routers

from . import views
# urlpatterns = [
#     path("", views.students, name="students"),
#     path("student_delete/<int:id>", views.student_delete, name="student_delete"),
# ]
router = routers.DefaultRouter()
router.register(r"", views.StudentViewSet)

urlpatterns = [
    path("", include(router.urls))
]