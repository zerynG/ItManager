from django.contrib import admin
from .models import Subcontractor

@admin.register(Subcontractor)
class SubcontractorAdmin(admin.ModelAdmin):
    list_display = ['name', 'contractor_type', 'inn', 'kpp', 'phone', 'email', 'is_active']
    list_filter = ['contractor_type', 'is_active', 'created_at']
    search_fields = ['name', 'inn', 'kpp', 'director_name', 'email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = [
        ('Основная информация', {
            'fields': ['name', 'contractor_type', 'is_active']
        }),
        ('Реквизиты', {
            'fields': ['inn', 'kpp', 'ogrn']
        }),
        ('Адреса', {
            'fields': ['legal_address', 'actual_address']
        }),
        ('Контакты', {
            'fields': ['phone', 'email', 'director_name']
        }),
        ('Банковские реквизиты', {
            'fields': ['bank_name', 'bank_account', 'corr_account', 'bik']
        }),
        ('Даты', {
            'fields': ['created_at', 'updated_at'],
            'classes': ['collapse']
        })
    ]