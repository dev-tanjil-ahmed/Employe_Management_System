from django.db import models

class Employee(models.Model):
    STATUS = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('resigned', 'Resigned'),
    ]
    DESIGNATION = [
        ('junior developer', 'Junior Developer'),
        ('senior developer', 'Senior Developer'),
        ('manager', 'Manager'),
    ]

    employee_name = models.CharField(max_length=20)
    employee_id = models.CharField(max_length=15, null= True, blank= True, unique=True)
    department = models.ForeignKey('Department', on_delete=models.CASCADE)
    designation = models.CharField(max_length=20, choices=DESIGNATION, default='junior developer')
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date = models.DateField(auto_now=False, auto_now_add=False)
    phone = models.CharField(max_length=15)
    email = models.EmailField(max_length=30, unique= True)
    status = models.CharField(max_length=20, choices=STATUS, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.employee_name

class Department(models.Model):
    department_name = models.CharField(max_length=25)
    description = models.TextField()

    def __str__(self):
        return self.department_name