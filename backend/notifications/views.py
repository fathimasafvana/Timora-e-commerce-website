
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import NotificationEmail
from .serializers import NotificationEmailSerializer


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = NotificationEmailSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return NotificationEmail.objects.filter(
            user=self.request.user
        ).order_by('-id')


# MARK NOTIFICATION AS READ
class MarkNotificationReadView(viewsets.ViewSet):

    permission_classes = [IsAuthenticated]

    def update(self, request, pk=None):

        try:
            notification = NotificationEmail.objects.get(
                pk=pk,
                user=request.user
            )

        except NotificationEmail.DoesNotExist:
            from rest_framework.response import Response
            from rest_framework import status

            return Response(
                {"message": "Notification not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        notification.is_read = True
        notification.save(update_fields=['is_read'])

        from rest_framework.response import Response
        from rest_framework import status

        return Response({
            "message": "Notification marked as read"
        }, status=status.HTTP_200_OK)
