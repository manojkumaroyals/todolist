




from django.urls import path
from . import views  # Import your app's views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('delete/<int:id>/', views.delete_task, name='delete_task'),
]



