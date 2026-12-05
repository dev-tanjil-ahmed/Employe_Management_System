from django.shortcuts import render, redirect
from . forms import EmployeeForm
from . models import Department, Employee
# Create your views here.

def dashboard(request):
    employees = Employee.objects.all()
    search = request.GET.get('search')
    department = request.GET.get('department')
    if search:
        employees = employees.filter(name__icontains=search)
    if department:
        employees = employees.filter(department_id=department)
    departments = Department.objects.all()
    context = {
        'employees': employees,
        'departments': departments,
    }

    return render(request, 'employee/employee_list.html', context)

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee/employee_list.html',{'employees': employees})

def employee_create(request):
    if request.method == 'POST':
       form = EmployeeForm(request.POST)
       if form.is_valid():
           form.save()
           return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employee/employee_create.html', {'form': form})

def department_list(request):
    departments = Department.objects.all()

    return render(request, 'employee/department_list.html',{'departments': departments})