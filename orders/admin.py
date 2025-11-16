import csv
from django.contrib import admin
from django.http import HttpResponse
from .models import Order


class OrderAdmin(admin.ModelAdmin):
    list_display = ('company', 'product', 'quantity', 'status', 'shipped_at', 'created_by', 'created_at')
    readonly_fields = ('created_by', 'created_at', 'company')

    actions = ['export_as_csv']

    def export_as_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'
        writer = csv.writer(response)
        writer.writerow(['ID', 'Product', 'Quantity', 'Status', 'Shipped At', 'Created By', 'Created At'])

        for order in queryset:
            writer.writerow([
                order.id,
                order.product.name,
                order.quantity,
                order.status,
                order.shipped_at,
                order.created_by.username if order.created_by else '',
                order.created_at,
            ])
        return response

    export_as_csv.short_description = "Export selected orders as CSV"


admin.site.register(Order, OrderAdmin)
