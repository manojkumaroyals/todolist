




# from django.shortcuts import render, redirect
# from .models import Task

# def task_list(request):
#     tasks = Task.objects.all()
#     return render(request, 'tasks/list.html', {'tasks': tasks})

# def delete_task(request, id):
#     task = Task.objects.get(id=id)
#     task.delete()
#     return redirect('task_list')



from django.shortcuts import render, redirect
from .models import Task

def task_list(request):
    # If form submitted, save new task
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:  # only if not empty
            Task.objects.create(title=title)
        return redirect('task_list')

    # Get all tasks from DB
    tasks = Task.objects.all()
    return render(request, 'tasks/list.html', {'tasks': tasks})


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task_list')
