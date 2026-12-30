
from django.db import models

from accounts.models import User


class NotificationEmail(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications_emails',
        null=True,
        blank=True
    )

    notification_type = models.CharField(max_length=100, null=True, blank=True)
    title = models.CharField(max_length=200, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    recipient_email = models.EmailField(max_length=150, null=True, blank=True)
    email_subject = models.CharField(max_length=255, null=True, blank=True)
    delivery_status = models.CharField(max_length=50, null=True, blank=True)
    is_read = models.BooleanField(null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)
    sent_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'notifications_emails'

    def __str__(self):
        return self.title or str(self.id)
