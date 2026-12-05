from django.urls import path
from . import views
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('employees/', views.employee_list, name='employee_list'),
    path('add_employees/', views.employee_create, name='employee_create'),
    path('departments/', views.department_list, name='department_list'),
]
