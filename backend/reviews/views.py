
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import ReviewStock
from .serializers import ReviewStockSerializer


class ReviewStockViewSet(viewsets.ModelViewSet):

    serializer_class = ReviewStockSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return ReviewStock.objects.filter(
            user=self.request.user,
            record_type='review'
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user,
            record_type='review'
        )

