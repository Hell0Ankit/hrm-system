from apps.testing_core import views
from django.urls import path

urlpatterns = [
    path('', views.Testing_corehome, name='TestingCoreHome'),
  
]

