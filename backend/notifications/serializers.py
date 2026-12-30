
from rest_framework import serializers
from .models import NotificationEmail


class NotificationEmailSerializer(serializers.ModelSerializer):

    class Meta:
        model = NotificationEmail
        fields = '__all__'

        read_only_fields = [
            'user',
            'notification_type',
            'title',
            'message',
            'recipient_email',
            'email_subject',
            'delivery_status',
            'sent_at',
            'created_at',
        ]
