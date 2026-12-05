from django import forms
from .models import Employee, Department

class EmployeeForm(forms.ModelForm):
    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        empty_label="Select Department"
    )

    class Meta:
        model = Employee
        fields = [
            'employee_name',
            'employee_id',
            'department',
            'designation',
            'salary',
            'joining_date',
            'phone',
            'email',
            'status',
        ]
        widgets = {'joining_date': forms.DateInput(attrs={'type': 'date'})}
