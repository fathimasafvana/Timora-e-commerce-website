
from django.db import models

from accounts.models import User
from products.models import Product


class ReviewStock(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='review_stock_records',
        null=True,
        blank=True
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        related_name='review_stock_records',
        null=True,
        blank=True
    )

    variant_id = models.IntegerField(null=True, blank=True)
    record_type = models.CharField(max_length=50, null=True, blank=True)
    rating = models.IntegerField(null=True, blank=True)
    review_text = models.TextField(null=True, blank=True)
    quantity_changed = models.IntegerField(null=True, blank=True)
    previous_stock = models.IntegerField(null=True, blank=True)
    new_stock = models.IntegerField(null=True, blank=True)
    change_reason = models.TextField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'reviews_stock'

    def __str__(self):
        return f"{self.record_type} - {self.id}"
