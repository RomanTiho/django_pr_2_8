from django.urls import path
from . import views

urlpatterns = [
    path('', views.maze_view, name='maze'),         
    path('solve/', views.solve_view, name='solve'),
]