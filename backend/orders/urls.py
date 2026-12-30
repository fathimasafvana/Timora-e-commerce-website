
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CartWishlistViewSet,
    OrderViewSet,
    PaymentRefundViewSet
)


router = DefaultRouter()

router.register(
    'cart-wishlist',
    CartWishlistViewSet,
    basename='cart-wishlist'
)

router.register(
    'orders',
    OrderViewSet,
    basename='orders'
)

router.register(
    'payments',
    PaymentRefundViewSet,
    basename='payments'
)


urlpatterns = [
    path('', include(router.urls)),
]
