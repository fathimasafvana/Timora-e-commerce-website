
from django.db import models

from accounts.models import User, UserAddress
from products.models import Product
from offers.models import OfferCouponDiscount


# 1. Cart and Wishlist Model
class CartWishlist(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cart_wishlist_items',
        null=True,
        blank=True
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='cart_wishlist_items',
        null=True,
        blank=True
    )

    variant_id = models.IntegerField(null=True, blank=True)
    item_type = models.CharField(max_length=30, null=True, blank=True)
    quantity = models.IntegerField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'cart_wishlist'

    def __str__(self):
        return f"{self.item_type} - {self.id}"


# 2. Order Model
class Order(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='orders',
        null=True,
        blank=True
    )

    address = models.ForeignKey(
        UserAddress,
        on_delete=models.SET_NULL,
        related_name='orders',
        null=True,
        blank=True
    )

    offer = models.ForeignKey(
        OfferCouponDiscount,
        on_delete=models.SET_NULL,
        related_name='orders',
        null=True,
        blank=True
    )

    order_number = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True
    )

    product_details = models.TextField(null=True, blank=True)

    total_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    discount_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    shipping_charge = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    tax_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    final_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    order_status = models.CharField(max_length=50, null=True, blank=True)
    payment_status = models.CharField(max_length=50, null=True, blank=True)
    tracking_number = models.CharField(max_length=150, null=True, blank=True)
    courier_name = models.CharField(max_length=150, null=True, blank=True)
    estimated_delivery = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)
    updated_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'orders'

    def __str__(self):
        return self.order_number or str(self.id)


# 3. Payment and Refund Model
class PaymentRefund(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='payments_refunds',
        null=True,
        blank=True
    )

    transaction_id = models.CharField(max_length=150, null=True, blank=True)
    payment_method = models.CharField(max_length=50, null=True, blank=True)

    amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    payment_status = models.CharField(max_length=50, null=True, blank=True)

    refund_amount = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )

    refund_reason = models.TextField(null=True, blank=True)
    refund_status = models.CharField(max_length=50, null=True, blank=True)
    payment_date = models.CharField(max_length=255, null=True, blank=True)
    refunded_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'payments_refunds'

    def __str__(self):
        return self.transaction_id or str(self.id)
