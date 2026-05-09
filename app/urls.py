from django.urls import path
from .views import home, detail, completedTask, create, update, delete


urlpatterns = [
    path('', home, name='home'),
    path('detail/<int:pk>/', detail, name='detail'),
    path('task/<int:pk>/complete/', completedTask, name='complete'),
    path('create/', create, name='create'),
    path('update/<int:pk>/', update, name='update'),
    path('delete/<int:pk>/', delete, name='delete'),
]

