
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import SupportChatAI
from .serializers import SupportChatAISerializer


class SupportChatAIViewSet(viewsets.ModelViewSet):

    serializer_class = SupportChatAISerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SupportChatAI.objects.filter(
            user=self.request.user
        ).order_by('-id')

    def perform_create(self, serializer):
        serializer.save(
            user=self.request.user,
            sender_type='user'
        )
