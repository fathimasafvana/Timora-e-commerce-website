
from rest_framework import serializers

from .models import (
    CartWishlist,
    Order,
    PaymentRefund
)


class CartWishlistSerializer(serializers.ModelSerializer):

    class Meta:
        model = CartWishlist
        fields = '__all__'
        read_only_fields = ['user']


class OrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ['user']


class PaymentRefundSerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentRefund
        fields = '__all__'
