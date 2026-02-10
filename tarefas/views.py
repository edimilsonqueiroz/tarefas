from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def home(request):
    tasks = Task.objects.all() 
    total_tasks = len(tasks)     
    completed_tasks = 0  
    remaining_tasks = 0  
    porc_concluida = 0  


    # Cálculo de tarefas concluídas
    for task in tasks:
        if task.done == True:
            completed_tasks += 1
    
    # Cálculo das tarefas restantes
    remaining_tasks = total_tasks - completed_tasks


    # Cálculo da porcentagem concluída
    if total_tasks > 0:
        porc_concluida = int((completed_tasks / total_tasks) * 100) 



    return render(request, 'tarefas/home.html',
        {
            'tasks': tasks,
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'remaining_tasks': remaining_tasks,
            'porc_concluida': porc_concluida,
        }
    )


def add(request):

    form = TaskForm(request.POST)

    if form.is_valid():
        form.save()

    return redirect('home')


def toggle(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.done = not task.done
    task.save()
    return redirect('home')


def delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('home')
   