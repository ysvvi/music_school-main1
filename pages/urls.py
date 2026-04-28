from django.urls import path

from . import views

urlpatterns = [
    path('o-shkole/', views.about_school, name='about_school'),
    path('kontakty/', views.contacts, name='contacts'),
    path('pravila-vnutrennego-rasporyadka/', views.internal_rules, name='internal_rules'),
]
