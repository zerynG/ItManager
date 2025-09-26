from django.contrib import admin
from .models import Contractor, Service

@admin.register(Contractor)
class ContractorAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'contract_type', 'tax_rate']
    list_filter = ['contract_type']
    search_fields = ['last_name', 'first_name']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'contractor', 'unit', 'rate']
    list_filter = ['unit']
    search_fields = ['name', 'contractor__last_name']