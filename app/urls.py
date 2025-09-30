from django.contrib import admin
from django.urls import path,include
from . import views
urlpatterns = [
    path('index',views.index,name='index'),
    path('',views.task_list,name='task_list'),
    path('add/',views.add_taks,name='add_task'),
    path('complete/<int:task_id>/',views.complete_task,name='complete_task' ),
    path('delete/<int:task_id>/',views.delete_task,name='delete_task'),
    
]
