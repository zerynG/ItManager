from django.contrib import admin
from .models import NMACost, ResourceItem


@admin.register(NMACost)
class NMACostAdmin(admin.ModelAdmin):
    list_display = ['project_name', 'development_period', 'total_cost', 'created_at']
    list_filter = ['created_at']
    search_fields = ['project_name']
    readonly_fields = ['total_cost', 'created_at', 'updated_at']
    fieldsets = (
        ('Основная информация', {
            'fields': ('project_name', 'development_period')
        }),
        ('Финансовая информация', {
            'fields': ('total_cost',)
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ResourceItem)
class ResourceItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'nmacost', 'quantity', 'unit', 'unit_cost', 'total_cost']
    list_filter = ['unit', 'nmacost']
    search_fields = ['name', 'description']
    readonly_fields = ['total_cost']

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        # Автоматически рассчитываем общую стоимость при отображении в админке
        if obj:
            form.base_fields['total_cost'].initial = obj.quantity * obj.unit_cost
        return form