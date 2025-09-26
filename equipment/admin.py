from django.contrib import admin
from .models import Equipment

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'acquisition_type', 'unit', 'service_cost_per_unit', 'operational_cost', 'is_active']
    list_filter = ['acquisition_type', 'unit', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['is_active']