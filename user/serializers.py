from rest_framework import serializers
from .models import (
    User, Product, Order, Cart, Location, Category,
    Promotion, Story, BonusCard, BonusTransaction, Notification,
    CartItem, OrderItem, ProductAvailability, Wishlist, WishlistItem
)


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone', 'birth_date', 
                  'notifications_enabled', 'email_confirmed', 'password']
        read_only_fields = ['id']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'parent']


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ['id', 'name', 'address', 'latitude', 'longitude', 'phone', 'working_hours']


class ProductAvailabilitySerializer(serializers.ModelSerializer):
    location_name = serializers.CharField(source='location.name', read_only=True)

    class Meta:
        model = ProductAvailability
        fields = ['id', 'product', 'location', 'location_name', 'quantity']


class ProductSerializer(serializers.ModelSerializer):
    availabilities = ProductAvailabilitySerializer(source='productavailability_set', many=True, read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'category', 'category_name', 'price', 
                  'discount_price', 'in_stock', 'stock_quantity', 'created_at', 'availabilities']
        read_only_fields = ['created_at']


class CartItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price = serializers.DecimalField(source='product.price', read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = CartItem
        fields = ['id', 'cart', 'product', 'product_name', 'product_price', 'quantity']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(source='cartitem_set', many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'user_email', 'created_at', 'updated_at', 'items']
        read_only_fields = ['created_at', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'order', 'product', 'product_name', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(source='orderitem_set', many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'user_email', 'total_price', 'status', 'created_at', 
                  'shipping_address', 'payment_method', 'items']
        read_only_fields = ['created_at']


class PromotionSerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField()

    class Meta:
        model = Promotion
        fields = ['id', 'title', 'description', 'image', 'start_date', 'end_date', 
                  'is_active', 'products_count']

    def get_products_count(self, obj):
        return obj.products.count()


class StorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = Story
        fields = ['id', 'title', 'image', 'product', 'product_name', 'created_at', 'expires_at']
        read_only_fields = ['created_at']


class BonusCardSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = BonusCard
        fields = ['id', 'user', 'user_email', 'balance', 'created_at']
        read_only_fields = ['created_at']


class BonusTransactionSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = BonusTransaction
        fields = ['id', 'user', 'user_email', 'amount', 'reason', 'created_at']
        read_only_fields = ['created_at']


class NotificationSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Notification
        fields = ['id', 'user', 'user_email', 'title', 'text', 'read', 'created_at']
        read_only_fields = ['created_at']


class WishlistItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price = serializers.DecimalField(source='product.price', read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = WishlistItem
        fields = ['id', 'wishlist', 'product', 'product_name', 'product_price', 'added_at']
        read_only_fields = ['added_at']


class WishlistSerializer(serializers.ModelSerializer):
    items = WishlistItemSerializer(source='wishlistitem_set', many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Wishlist
        fields = ['id', 'user', 'user_email', 'created_at', 'items']
        read_only_fields = ['created_at']
