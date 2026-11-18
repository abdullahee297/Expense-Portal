
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from .models import User
from .serializers import (
    UserSerializer,
    PortalTokenObtainPairSerializer,
    EmployeeCreateSerializer,
    EmployeeUpdateSerializer,
)

from .permissions import IsPortalAdmin


# LOGIN API
class PortalLoginView(TokenObtainPairView):

    serializer_class = PortalTokenObtainPairSerializer


# CURRENT USER API
class CurrentUserView(generics.RetrieveAPIView):

    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):

        return self.request.user


# LOGOUT API
class LogoutView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response(
                {'detail': 'Refresh token is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            token = RefreshToken(refresh_token)
            token.blacklist()

            return Response(
                {'detail': 'Logged out successfully.'},
                status=status.HTTP_205_RESET_CONTENT
            )

        except TokenError:

            return Response(
                {'detail': 'Invalid or expired refresh token.'},
                status=status.HTTP_400_BAD_REQUEST
            )


# EMPLOYEE LIST AND CREATION
class EmployeeListCreateView(generics.ListCreateAPIView):

    permission_classes = [
        IsAuthenticated,
        IsPortalAdmin
    ]

    def get_queryset(self):
        return User.objects.filter(
            role=User.Role.EMPLOYEE
        ).order_by('full_name')

    def get_serializer_class(self):

        if self.request.method == 'GET':
            return UserSerializer

        if self.request.method == 'POST':
            return EmployeeCreateSerializer

        return EmployeeUpdateSerializer



# EMPLOYEE DETAILS AND UPDATE
class EmployeeDetailView(generics.RetrieveUpdateAPIView):

    permission_classes = [
        IsAuthenticated,
        IsPortalAdmin
    ]

    serializer_class = EmployeeUpdateSerializer

    def get_queryset(self):

        return User.objects.filter(
            role=User.Role.EMPLOYEE
        )
