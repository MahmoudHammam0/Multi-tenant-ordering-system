from django.utils import timezone
from django.db import models
from core.models import CustomUser, Company
from products.models import Product


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('success', 'Success'),
        ('failed', 'Failed'),
    ]
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    created_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, related_name='orders_created')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    shipped_at = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        self.company = self.product.company

        if self.status == 'success' and self.shipped_at is None:
            self.shipped_at = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order {self.id} ({self.company.name})"
