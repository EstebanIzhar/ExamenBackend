from django.urls import path 
from . import views

urlpatterns = [
    path('', views.lista_auto, name = 'lista_autos'),
    path('agregar/', views.add_auto, name= 'add_auto'),
]
