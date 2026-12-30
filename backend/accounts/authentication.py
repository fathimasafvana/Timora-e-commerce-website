
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.settings import api_settings

from .models import User


class CustomJWTAuthentication(JWTAuthentication):

    def get_user(self, validated_token):

        user_id = validated_token.get(
            api_settings.USER_ID_CLAIM
        )

        if user_id is None:
            raise AuthenticationFailed("User ID not found.")

        try:
            user = User.objects.get(
                pk=user_id
            )
        except User.DoesNotExist:
            raise AuthenticationFailed("User not found.")

        if user.is_blocked:
            raise AuthenticationFailed("Your account is blocked.")

        return user
