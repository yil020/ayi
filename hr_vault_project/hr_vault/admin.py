from django.contrib import admin
from .models import EmployeeRecord

@admin.register(EmployeeRecord)
class EmployeeRecordAdmin(admin.ModelAdmin):
    list_display = ('employee_name', 'department', 'added_by', 'created_at')
    list_filter = ('department', 'created_at', 'added_by')
    search_fields = ('employee_name', 'department')
    readonly_fields = ('added_by', 'created_at')
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.added_by = request.user
        super().save_model(request, obj, form, change)

