
from rest_framework import serializers
from .models import User, UserAddress


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'phone',
            'password',
        ]

    def create(self, validated_data):
        from django.contrib.auth.hashers import make_password

        validated_data['password'] = make_password(
            validated_data['password']
        )

        return User.objects.create(**validated_data)


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'phone',
            'profile_image',
            'is_verified',
            'is_blocked',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'email',
            'is_verified',
            'is_blocked',
            'created_at',
        ]


class AddressSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserAddress
        fields = [
            'id',
            'full_name',
            'phone',
            'address_line1',
            'address_line2',
            'city',
            'state',
            'pincode',
            'country',
            'is_default',
        ]
