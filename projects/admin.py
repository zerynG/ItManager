from django.contrib import admin
from .models import Project, ProjectResource

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'customer', 'start_date', 'end_date', 'total_cost', 'created_by']
    list_filter = ['start_date', 'end_date', 'customer']
    search_fields = ['name', 'description']

@admin.register(ProjectResource)
class ProjectResourceAdmin(admin.ModelAdmin):
    list_display = ['name', 'project', 'resource_type', 'service_name', 'cost_price', 'final_cost']
    list_filter = ['resource_type', 'project']
    search_fields = ['name', 'service_name']