from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    company = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'company', 'name', 'price', 'stock',
            'created_by', 'created_at', 'last_updated_at', 'is_active'
        ]

    def create(self, validated_data):
        request = self.context['request']
        if 'company' in request.data:
            raise serializers.ValidationError("You cannot set company manually.")
        user = self.context['request'].user
        validated_data['company'] = user.company
        validated_data['created_by'] = user
        return super().create(validated_data)
