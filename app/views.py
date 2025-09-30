from django.shortcuts import render,redirect,HttpResponse
from .models import Task
from .forms import TaskForm
# Create your views here.
def index(request):
    return render(request,'app/base.html')
def task_list(request):
    tasks=Task.objects.all()
    return render(request,'app/task_list.html',{'apple':tasks})

def add_taks(request):
    if request.method == 'POST':
        form =TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return  redirect('task_list')
    else:
        form=TaskForm()
    return render(request,'app/add_task.html',{'form':form})

def complete_task(request,task_id):
    task=Task.objects.get(id=task_id) 
    task.completed=True
    task.save()
    return redirect('task_list')

def delete_task(request,task_id):
    task=Task.objects.get(id=task_id)
    task.delete()
    return redirect('task_list')

    