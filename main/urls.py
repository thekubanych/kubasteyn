"""
URL configuration for main project.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from user.views import (
    UserViewSet, ProductViewSet, OrderViewSet, CartViewSet,
    LocationViewSet, CategoryViewSet, PromotionViewSet, StoryViewSet,
    BonusCardViewSet, BonusTransactionViewSet, NotificationViewSet,
    CartItemViewSet, OrderItemViewSet, ProductAvailabilityViewSet,
    WishlistViewSet, WishlistItemViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'products', ProductViewSet, basename='product')
router.register(r'orders', OrderViewSet, basename='order')
router.register(r'carts', CartViewSet, basename='cart')
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'promotions', PromotionViewSet, basename='promotion')
router.register(r'stories', StoryViewSet, basename='story')
router.register(r'bonus-cards', BonusCardViewSet, basename='bonus-card')
router.register(r'bonus-transactions', BonusTransactionViewSet, basename='bonus-transaction')
router.register(r'notifications', NotificationViewSet, basename='notification')
router.register(r'cart-items', CartItemViewSet, basename='cart-item')
router.register(r'order-items', OrderItemViewSet, basename='order-item')
router.register(r'product-availability', ProductAvailabilityViewSet, basename='product-availability')
router.register(r'wishlists', WishlistViewSet, basename='wishlist')
router.register(r'wishlist-items', WishlistItemViewSet, basename='wishlist-item')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
