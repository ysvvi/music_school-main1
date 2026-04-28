from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("call-request/", views.call_request, name="call_request"),
    path("trial-request/", views.trial_request, name="trial_request"),
]
