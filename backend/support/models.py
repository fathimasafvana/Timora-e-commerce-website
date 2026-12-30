
from django.db import models

from accounts.models import User


# 1. Support, Chat and AI Model
class SupportChatAI(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='support_chat_ai',
        null=True,
        blank=True
    )

    session_type = models.CharField(max_length=50, null=True, blank=True)
    ticket_number = models.CharField(max_length=100, null=True, blank=True)
    subject = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    conversation_id = models.CharField(max_length=100, null=True, blank=True)
    sender_type = models.CharField(max_length=50, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    attachment = models.CharField(max_length=255, null=True, blank=True)
    ai_setting_name = models.CharField(max_length=150, null=True, blank=True)
    ai_setting_value = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)
    updated_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'support_chat_ai'

    def __str__(self):
        return self.ticket_number or str(self.id)


# 2. Reports and Admin Logs Model
class ReportAdminLog(models.Model):
    report_name = models.CharField(max_length=150, null=True, blank=True)
    report_type = models.CharField(max_length=100, null=True, blank=True)
    filter_data = models.TextField(null=True, blank=True)
    file_path = models.CharField(max_length=255, null=True, blank=True)
    activity_type = models.CharField(max_length=100, null=True, blank=True)
    module = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    ip_address = models.CharField(max_length=50, null=True, blank=True)
    created_at = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'reports_admin_logs'

    def __str__(self):
        return self.report_name or str(self.id)
