
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import SupportChatAIViewSet

router = DefaultRouter()

router.register(
    'chats',
    SupportChatAIViewSet,
    basename='support-chat'
)

urlpatterns = [
    path('', include(router.urls)),
]
