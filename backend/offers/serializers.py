
from rest_framework import serializers
from .models import OfferCouponDiscount


class OfferCouponDiscountSerializer(serializers.ModelSerializer):

    class Meta:
        model = OfferCouponDiscount
        fields = '__all__'
