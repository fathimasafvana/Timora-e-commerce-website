
from django.db import models


class OfferCouponDiscount(models.Model):
    offer_name = models.CharField(max_length=150, null=True, blank=True)
    offer_description = models.TextField(null=True, blank=True)
    offer_code = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True
    )
    offer_type = models.CharField(max_length=50, null=True, blank=True)
    discount_type = models.CharField(max_length=50, null=True, blank=True)
    discount_value = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )
    target_type = models.CharField(max_length=50, null=True, blank=True)
    target_id = models.IntegerField(null=True, blank=True)
    minimum_order_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )
    maximum_discount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )
    usage_limit = models.IntegerField(null=True, blank=True)
    used_count = models.IntegerField(null=True, blank=True)
    start_date = models.CharField(max_length=255, null=True, blank=True)
    end_date = models.CharField(max_length=255, null=True, blank=True)
    banner_image = models.CharField(max_length=255, null=True, blank=True)
    status = models.BooleanField(null=True, blank=True)

    class Meta:
        db_table = 'offers_coupons_discounts'

    def __str__(self):
        return self.offer_name or str(self.id)
