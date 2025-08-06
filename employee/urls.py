from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.list_Employes, name="liste"),
    path('add/',views.add_emp, name="add"),
    path('modif/<int:id>',views.modif, name="modif"),
    path('delete/<int:id>',views.delete, name="delete"),
]