from django.urls import path

from . import views

urlpatterns = [
    path('postupayushchim/', views.admissions_home, name='admissions_home'),
    path('otdeleniya/<slug:department_slug>/', views.department_detail, name='department_detail'),
]
