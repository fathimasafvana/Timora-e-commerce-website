
from rest_framework import serializers
from .models import SupportChatAI


class SupportChatAISerializer(serializers.ModelSerializer):

    class Meta:
        model = SupportChatAI
        fields = '__all__'

        read_only_fields = [
            'user',
            'ticket_number',
            'sender_type',
            'status',
            'ai_setting_name',
            'ai_setting_value',
            'created_at',
            'updated_at',
        ]
