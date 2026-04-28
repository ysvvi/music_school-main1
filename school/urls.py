from django.urls import path

from . import views

urlpatterns = [
    path('prepodavatelskiy-sostav/', views.teacher_list, name='teacher_list'),
    path('attestatsiya/', views.attestation, name='attestation'),
    path('attestatsiya/file/', views.attestation_file, name='attestation_file'),
]
