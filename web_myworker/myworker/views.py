from django.db.models import Q
from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponseNotFound
from .models import Company, Employee



def index(request):
    employees = Employee.objects.all()

    return render(request, 'index.html',{'employees':employees})


def create_employee(request):
    employee = Employee.objects.get(id=id)
    if request.method == 'POST':
        employee.employee_fio=request.POST.get('employee_fio')
        employee.passport_series=request.POST.get('passport_series')
        employee.passport_number=request.POST.get('passport_number')
        employee.address=request.POST.get('address')
        employee.position=request.POST.get('position')
        employee.company=request.POST.get('company')
        employee.start_date=request.POST.get('start_date')
        return HttpResponseRedirect('/')
    return render(request, 'create_employee.html', {'employee':employee})

def delete_employee(request):
    employee = Employee.objects.get(id=id)
    employee.delete()
    return HttpResponseRedirect('/')



