from django import forms
from .models import EmployeeRecord

class EmployeeRecordForm(forms.ModelForm):
    class Meta:
        model = EmployeeRecord
        fields = ['employee_name', 'department', 'bank_account_number', 'annual_salary']
        widgets = {
            'employee_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Employee Name'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department'}),
            'bank_account_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bank Account Number'}),
            'annual_salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Annual Salary'}),
        }
        labels = {
            'employee_name': 'Employee Name',
            'department': 'Department',
            'bank_account_number': 'Bank Account Number',
            'annual_salary': 'Annual Salary ($)',
        }
