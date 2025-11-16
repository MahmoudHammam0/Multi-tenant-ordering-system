from rest_framework import serializers
from .models import Order
from products.models import Product
from django.utils import timezone
from django.db.models import F
import logging


logger = logging.getLogger('orders')


class OrderSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    company = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'company', 'product', 'quantity',
            'created_by', 'created_at', 'status', 'shipped_at'
        ]
        read_only_fields = ['created_by', 'company', 'created_at', 'shipped_at']

    def validate(self, data):
        user = self.context['request'].user
        product = data['product']

        if product.company != user.company:
            raise serializers.ValidationError("You cannot order products from another company.")
        
        quantity = data.get('quantity')
        if quantity and quantity > product.stock:
            raise serializers.ValidationError({
                "quantity": "Quantity exceeds available stock."
            })
        
        if quantity and quantity <= 0:
            raise serializers.ValidationError({
                "quantity": "Ensure this value is greater than 0."
            })

        return data

    def validate_product(self, product):
        if not product.is_active:
            raise serializers.ValidationError("Product is inactive.")
        return product

    def create(self, validated_data):
        user = self.context['request'].user
        product = validated_data['product']
        quantity = validated_data['quantity']
        
        if validated_data.get('status') == 'success':
            updated_count = Product.objects.filter(
                id=product.id,
                stock__gte=quantity,
                is_active=True
            ).update(stock=F('stock') - quantity)
            
            if updated_count == 0:
                raise serializers.ValidationError(
                    "Insufficient stock or product is inactive."
                )
            
            product.refresh_from_db()

        validated_data['created_by'] = user
        validated_data['company'] = product.company
        order = super().create(validated_data)

        if order.status == 'success':
            self.log_order_email(order)

        return order

    def update(self, instance, validated_data):
        user = self.context['request'].user
        if user.role == 'operator' and instance.created_at.date() != timezone.now().date():
            raise serializers.ValidationError("Operators can only edit orders created today.")
        instance = super().update(instance, validated_data)
        if instance.status == 'success' and instance.shipped_at is None:
            instance.shipped_at = timezone.now()
            instance.save()
            self.log_order_email(instance)
        return instance

    def log_order_email(self, order: Order):
        logger.info(f"Order {order.id} for {order.company.name} by {order.created_by} succeeded.")
