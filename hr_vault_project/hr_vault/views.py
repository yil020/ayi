from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from .models import EmployeeRecord
from .forms import EmployeeRecordForm

def login_view(request):
    """Handle user login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('employee_list')
        else:
            return render(request, 'hr_vault/login.html', {'error': 'Invalid username or password'})
    return render(request, 'hr_vault/login.html')

def logout_view(request):
    """Handle user logout"""
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def add_employee(request):
    """Add a new employee record - requires authentication"""
    if request.method == 'POST':
        form = EmployeeRecordForm(request.POST)
        if form.is_valid():
            employee = form.save(commit=False)
            employee.added_by = request.user
            employee.save()
            return redirect('employee_list')
    else:
        form = EmployeeRecordForm()
    
    return render(request, 'hr_vault/add_employee.html', {'form': form})

@login_required(login_url='login')
def employee_list(request):
    """List all employee records - requires authentication"""
    employees = EmployeeRecord.objects.all()
    return render(request, 'hr_vault/employee_list.html', {'employees': employees})


