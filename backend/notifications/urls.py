
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    NotificationViewSet,
    MarkNotificationReadView
)

router = DefaultRouter()

router.register(
    'notifications',
    NotificationViewSet,
    basename='notifications'
)

urlpatterns = [
    path('', include(router.urls)),

    path(
        'notifications/<int:pk>/read/',
        MarkNotificationReadView.as_view({'patch': 'update'}),
        name='mark-notification-read'
    ),
]
