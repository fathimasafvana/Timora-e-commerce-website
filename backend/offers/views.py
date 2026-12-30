
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import OfferCouponDiscount
from .serializers import OfferCouponDiscountSerializer


# OFFER VIEW
class OfferViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = OfferCouponDiscount.objects.all()

    serializer_class = OfferCouponDiscountSerializer

    permission_classes = [AllowAny]
