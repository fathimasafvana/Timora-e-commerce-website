
from django.contrib.auth.hashers import check_password

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import AuthenticationFailed

from .models import User, UserAddress
from .serializers import (
    RegisterSerializer,
    ProfileSerializer,
    AddressSerializer
)


# USER REGISTRATION
class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        if serializer.is_valid():

            user = serializer.save()

            return Response({
                "message": "Registration successful",
                "user": ProfileSerializer(user).data
            }, status=status.HTTP_201_CREATED)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# USER LOGIN
class LoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        email = request.data.get('email', '').strip().lower()
        password = request.data.get('password', '')

        if not email or not password:
            return Response({
                "message": "Email and password are required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return Response({
                "message": "Invalid email or password"
            }, status=status.HTTP_401_UNAUTHORIZED)

        if not check_password(password, user.password):
            return Response({
                "message": "Invalid email or password"
            }, status=status.HTTP_401_UNAUTHORIZED)

        if user.is_blocked:
            return Response({
                "message": "Your account is blocked"
            }, status=status.HTTP_403_FORBIDDEN)

        refresh = RefreshToken.for_user(user)

        return Response({
            "message": "Login successful",
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": ProfileSerializer(user).data
        }, status=status.HTTP_200_OK)


# REFRESH ACCESS TOKEN
class RefreshView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response({
                "message": "Refresh token is required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            refresh = RefreshToken(refresh_token)

            user_id = refresh.get('user_id')
            user = User.objects.get(pk=user_id)

            if user.is_blocked:
                raise AuthenticationFailed(
                    "Your account is blocked."
                )

            return Response({
                "access": str(refresh.access_token)
            })

        except Exception:
            return Response({
                "message": "Invalid or expired refresh token"
            }, status=status.HTTP_401_UNAUTHORIZED)


# USER PROFILE
class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = ProfileSerializer(request.user)

        return Response(serializer.data)

    def patch(self, request):

        serializer = ProfileSerializer(
            request.user,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ADDRESS LIST AND CREATE
class AddressListCreateView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        addresses = UserAddress.objects.filter(
            user=request.user
        )

        serializer = AddressSerializer(
            addresses,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = AddressSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ADDRESS UPDATE AND DELETE
class AddressDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            return UserAddress.objects.get(
                pk=pk,
                user=user
            )
        except UserAddress.DoesNotExist:
            return None

    def patch(self, request, pk):

        address = self.get_object(pk, request.user)

        if address is None:
            return Response(
                {"message": "Address not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = AddressSerializer(
            address,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        address = self.get_object(pk, request.user)

        if address is None:
            return Response(
                {"message": "Address not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        address.delete()

        return Response(
            {"message": "Address deleted successfully"},
            status=status.HTTP_200_OK
        )
    
# USER LOGOUT
class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response({
                'message': 'Refresh token is required'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            token = RefreshToken(refresh_token)

            if str(token['user_id']) != str(request.user.id):
                return Response({
                    'message': 'Invalid token'
                }, status=status.HTTP_403_FORBIDDEN)

            token.blacklist()

            return Response({
                'message': 'Logout successful'
            }, status=status.HTTP_200_OK)

        except Exception:
            return Response({
                'message': 'Invalid or expired refresh token'
            }, status=status.HTTP_400_BAD_REQUEST)

