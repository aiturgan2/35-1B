from rest_framework import serializers

from app.product.models import Product, Order


class ProductSerializer(serializers.ModelSerializer):
    seller_email = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'seller_email', 'created_at']

    def get_seller_email(self, obj):
        return obj.seller.email if obj.seller else None


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'created_at']
        read_only_fields = ['id', 'created_at']


class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.SerializerMethodField()
    buyer_email = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'product', 'product_name', 'buyer_email', 'quantity', 'created_at']
        read_only_fields = ['product_name', 'buyer_email', 'created_at']

    def get_product_name(self, obj):
        return obj.product.name if obj.product else None

    def get_buyer_email(self, obj):
        return obj.buyer.email if obj.buyer else None
