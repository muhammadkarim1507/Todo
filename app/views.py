from django.shortcuts import render, get_object_or_404, redirect
from .models import Todo
from .forms import CreateForm
from django.http import HttpResponseForbidden, HttpResponse


# Create your views here.

def home(request):
    tasks = Todo.objects.all()
    context = {
        'tasks': tasks
    }
    return render(request, 'home.html', context)

def detail(request, pk):
    task = get_object_or_404(Todo, id=pk)
    context = {
        'task': task
    }
    return render(request, 'detail.html', context)

def completedTask(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    task.is_completed = True
    task.save()
    return redirect(detail, pk=task.pk)

def create(request):
    if request.method == 'POST':
        form = CreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CreateForm()
    context = {
        'form': form
    }
    return render(request, 'create.html', context)

def update(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    if task.is_completed:
        return HttpResponseForbidden("Endi kech task tugatilgan!")
    form = CreateForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
    context = {
        'form': form
    }
    return render(request, 'update.html', context)


def delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    
    if request.method == 'POST':
        if task.is_completed:
            task.delete()
            return redirect('home')
        else:
            return HttpResponse("Bu hali tugamagan!")