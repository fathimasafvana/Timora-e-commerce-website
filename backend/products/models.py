
from django.db import models


# 1. Category Model
class Category(models.Model):
    category_name = models.CharField(max_length=150, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.CharField(max_length=255, null=True, blank=True)
    is_blocked = models.BooleanField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'categories'

    def __str__(self):
        return self.category_name or str(self.id)


# 2. Brand Model
class Brand(models.Model):
    brand_name = models.CharField(max_length=150, null=True, blank=True)
    logo = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    status = models.BooleanField(null=True, blank=True)

    class Meta:
        db_table = 'brands'

    def __str__(self):
        return self.brand_name or str(self.id)


# 3. Collection Model
class Collection(models.Model):
    collection_name = models.CharField(max_length=150, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    banner_image = models.CharField(max_length=255, null=True, blank=True)
    product_ids = models.TextField(null=True, blank=True)
    is_featured = models.BooleanField(null=True, blank=True)
    status = models.BooleanField(null=True, blank=True)
    start_date = models.CharField(max_length=255, null=True, blank=True)
    end_date = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'collections'

    def __str__(self):
        return self.collection_name or str(self.id)


# 4. Product Model
class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        related_name='products',
        null=True,
        blank=True
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.SET_NULL,
        related_name='products',
        null=True,
        blank=True
    )

    product_name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    specification = models.TextField(null=True, blank=True)
    warranty = models.CharField(max_length=100, null=True, blank=True)
    base_price = models.DecimalField(
        max_digits=10, decimal_places=2,
        null=True, blank=True
    )
    images = models.TextField(null=True, blank=True)
    variants = models.TextField(null=True, blank=True)
    sku = models.CharField(max_length=100, null=True, blank=True)
    stock = models.IntegerField(null=True, blank=True)
    status = models.BooleanField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)
    updated_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'products'

    def __str__(self):
        return self.product_name or str(self.id)
