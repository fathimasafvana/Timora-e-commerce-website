
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ReviewStockViewSet


router = DefaultRouter()

router.register(
    'reviews',
    ReviewStockViewSet,
    basename='reviews'
)


urlpatterns = [
    path('', include(router.urls)),
]
