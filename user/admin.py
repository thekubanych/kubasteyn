from django.contrib import admin
from .models import (User, Category, Product, Location, ProductAvailability, 
                     Cart, CartItem, Order, OrderItem, Wishlist, WishlistItem,
                     Promotion, Story, BonusCard, BonusTransaction, Notification)



class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

class ProductAvailabilityInline(admin.TabularInline):
    model = ProductAvailability
    extra = 1

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'phone', 'is_staff']
    search_fields = ['username', 'email', 'phone']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'in_stock']
    list_filter = ['category', 'in_stock']
    search_fields = ['name', 'description']
    inlines = [ProductAvailabilityInline]

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user__email', 'user__username']
    inlines = [OrderItemInline]

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    inlines = [CartItemInline]

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'phone']
    search_fields = ['name', 'address']

admin.site.register(Category)
admin.site.register(Promotion)
admin.site.register(Story)
admin.site.register(BonusCard)
admin.site.register(BonusTransaction)
admin.site.register(Notification)
admin.site.register(Wishlist)
admin.site.register(WishlistItem)
