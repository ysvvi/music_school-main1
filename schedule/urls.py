from django.urls import path

from . import views

urlpatterns = [
    path("raspisanie/", views.student_schedule, name="student_schedule"),
    path("raspisanie-uchitelya/", views.teacher_schedule, name="teacher_schedule"),
]
