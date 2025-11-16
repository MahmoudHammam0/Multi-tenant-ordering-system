from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Company, CustomUser


class CompanyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'company', 'role', 'is_staff')
    fieldsets = (
        ('Company & Role', {'fields': ('company', 'role')}),
        ('Personal info', {'fields': ('username', 'email')}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "password1", "password2", "company", "role"),
            },
        ),
    )


admin.site.register(Company, CompanyAdmin)
admin.site.register(CustomUser, CustomUserAdmin)
