from django.contrib import admin
from .models import Workspace, WorkspaceMember

@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    list_display = ['name', 'subdomain', 'admin', 'created_at', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'subdomain', 'admin__username']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(WorkspaceMember)
class WorkspaceMemberAdmin(admin.ModelAdmin):
    list_display = ['workspace', 'user', 'permission', 'joined_at']
    list_filter = ['permission', 'joined_at']
    search_fields = ['workspace__name', 'user__username']