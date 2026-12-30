
from django.db import models


# 1. Admin Model
class Admin(models.Model):
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    username = models.CharField(max_length=100, unique=True, null=True, blank=True)
    email = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    password = models.CharField(max_length=255, null=True, blank=True)
    profile_image = models.CharField(max_length=255, null=True, blank=True)
    is_active = models.BooleanField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'admins'

    def __str__(self):
        return self.username or str(self.id)


# 2. User Model
class User(models.Model):
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    password = models.CharField(max_length=255, null=True, blank=True)
    profile_image = models.CharField(max_length=255, null=True, blank=True)
    otp_hash = models.CharField(max_length=255, null=True, blank=True)
    otp_expiry = models.CharField(max_length=255, null=True, blank=True)
    reset_token_hash = models.CharField(max_length=255, null=True, blank=True)
    is_verified = models.BooleanField(null=True, blank=True)
    is_blocked = models.BooleanField(null=True, blank=True)
    refresh_token_hash = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)
    updated_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.email or str(self.id)


# 3. User Address Model
class UserAddress(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='addresses',
        null=True,
        blank=True
    )
    full_name = models.CharField(max_length=150, null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    address_line1 = models.CharField(max_length=255, null=True, blank=True)
    address_line2 = models.CharField(max_length=255, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    pincode = models.CharField(max_length=15, null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)
    is_default = models.BooleanField(null=True, blank=True)

    class Meta:
        db_table = 'user_addresses'

    def __str__(self):
        return self.full_name or str(self.id)
