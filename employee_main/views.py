from django.shortcuts import render, get_object_or_404
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth.decorators import login_required, permission_required

# Create your views here.

def fetchEmployees(request):
    employees = Employee.objects.all().order_by('-id')

    context ={
        'employees' : employees
    }

    return render(request,'home.html',context)


@login_required
@permission_required('employee_main.add_employee', raise_exception=True)
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=Employee)
        if form.is_valid():
            form.save()
            form = EmployeeForm()
        else:
            print(form.errors)
    else:
        form = EmployeeForm()

    context = {
        'form': form
    }
    return render(request, 'add_employee.html', context)
