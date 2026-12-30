from rest_framework import serializers
from .models import ReviewStock


class ReviewStockSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReviewStock
        fields = '__all__'
        read_only_fields = ['user']