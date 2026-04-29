from django.shortcuts import render, redirect

from .forms import EmployeeForm

from .models import Employee


def add_employee(request):

    if request.method == "POST":

        form = EmployeeForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('high_salary')

        else:

            print(form.errors)

    else:

        form = EmployeeForm()

    return render(
        request,
        'add_employee.html',
        {'form': form}
    )


def high_salary(request):

    employees = Employee.objects.filter(
        salary__gt=50000
    )

    return render(
        request,
        'high_salary.html',
        {'employees': employees}
    )