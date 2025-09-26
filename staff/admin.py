# staff/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Профиль'


class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'get_patronymic', 'get_position', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')

    def get_patronymic(self, obj):
        try:
            return obj.profile.patronymic
        except UserProfile.DoesNotExist:
            return ''

    get_patronymic.short_description = 'Отчество'

    def get_position(self, obj):
        try:
            return obj.profile.position
        except UserProfile.DoesNotExist:
            return ''

    get_position.short_description = 'Должность'


# Перерегистрируем User с кастомным админом
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'patronymic', 'position')
    search_fields = ('user__username', 'user__last_name', 'user__first_name', 'patronymic', 'position')