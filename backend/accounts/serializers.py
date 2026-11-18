
from rest_framework import serializers
from rest_framework_simplejwt.serializers import (
    TokenObtainPairSerializer
)
from django.contrib.auth.password_validation import validate_password

from .models import User


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            'id',
            'employee_id',
            'full_name',
            'email',
            'role',
            'department',
            'phone',
            'is_active',
            'date_joined',
        ]

        read_only_fields = fields



from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from accounts.models import User


class PortalTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token["role"] = user.role
        token["full_name"] = user.full_name
        token["employee_id"] = user.employee_id

        return token

    def validate(self, attrs):
        login_value = attrs.get("email", "").strip()

        # Allow employee ID as an alternative to email.
        if "@" not in login_value:
            user = User.objects.filter(
                employee_id__iexact=login_value
            ).first()

            if user:
                attrs["email"] = user.email

        data = super().validate(attrs)

        data["user"] = UserSerializer(self.user).data

        return data


class EmployeeCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    class Meta:
        model = User

        fields = [
            'employee_id',
            'full_name',
            'email',
            'department',
            'phone',
            'password',
        ]

    def create(self, validated_data):

        password = validated_data.pop('password')

        return User.objects.create_user(
            password=password,
            role=User.Role.EMPLOYEE,
            is_staff=False,
            is_superuser=False,
            **validated_data
        )


class EmployeeUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            'email',
            'full_name',
            'department',
            'phone',
            'is_active',
        ]
