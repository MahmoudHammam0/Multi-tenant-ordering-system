from django.contrib import admin
from .models import Product


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'stock', 'price', 'created_by', 'created_at', 'last_updated_at', 'is_active')
    readonly_fields = ('created_by', 'created_at', 'company')

    actions = ['mark_inactive']

    def mark_inactive(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f"{updated} product(s) marked inactive.")
    mark_inactive.short_description = "Mark selected products as inactive"


admin.site.register(Product, ProductAdmin)
