
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import (
    CartWishlist,
    Order,
    PaymentRefund
)

from .serializers import (
    CartWishlistSerializer,
    OrderSerializer,
    PaymentRefundSerializer
)


# CART AND WISHLIST
class CartWishlistViewSet(viewsets.ModelViewSet):

    serializer_class = CartWishlistSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartWishlist.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# ORDERS
class OrderViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        )


# PAYMENTS AND REFUNDS
class PaymentRefundViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = PaymentRefundSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return PaymentRefund.objects.filter(
            order__user=self.request.user
        )
