from rest_framework import serializers
from .models import NetworkNode, Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title', 'model', 'market_release_date']

class NetworkNodeSerializer(serializers.ModelSerializer):
    # ВАЖНО: без source — DRF сам возьмёт свойство .level у модели
    level = serializers.IntegerField(read_only=True)
    products = ProductSerializer(many=True, read_only=True)

    class Meta:
        model = NetworkNode
        read_only_fields = ['debt_to_supplier', 'created_at', 'level']
        fields = [
            'id', 'name', 'email', 'country', 'city', 'street', 'building',
            'supplier', 'debt_to_supplier', 'created_at', 'level', 'products'
        ]

class NetworkNodeCreateUpdateSerializer(NetworkNodeSerializer):
    def validate(self, attrs):
        if 'debt_to_supplier' in self.initial_data:
            raise serializers.ValidationError(
                {'debt_to_supplier': 'Изменение задолженности через API запрещено.'}
            )
        return super().validate(attrs)
