from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'middle_name', 'position', 'salary', 'tax_rate', 'is_active']
    list_filter = ['position', 'tax_rate', 'is_active', 'created_at']
    search_fields = ['last_name', 'first_name', 'middle_name', 'position']
    list_editable = ['is_active']
    ordering = ['last_name', 'first_name']