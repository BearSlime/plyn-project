from datetime import date
from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.order_by('due_date', '-created_at')
    today = date.today()
    today_tasks = Task.objects.filter(due_date=today, completed=False)

    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(completed=True).count()
    completion_rate = int((completed_tasks / total_tasks) * 100) if total_tasks > 0 else 0

    return render(request, 'task_list.html', {
        'tasks': tasks,
        'today_tasks': today_tasks,
        'completion_rate': completion_rate,
        'today': today,
    })

def task_new(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'task_form.html', {'form': form})

def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'task_form.html', {'form': form, 'edit': True})

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect('task_list')
    return render(request, 'task_confirm_delete.html', {'task': task})

def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')
