from django.urls import path

from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    PortalLoginView,
    CurrentUserView,
    LogoutView,
    EmployeeListCreateView,
    EmployeeDetailView,
)

urlpatterns = [

    path(
        'auth/login/',
        PortalLoginView.as_view(),
        name='login'
    ),

    path(
        'auth/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    path(
        'auth/logout/',
        LogoutView.as_view(),
        name='logout'
    ),

    path(
        'auth/me/',
        CurrentUserView.as_view(),
        name='current_user'
    ),

    path(
        'employees/',
        EmployeeListCreateView.as_view(),
        name='employee_list_create'
    ),

    path(
        'employees/<int:pk>/',
        EmployeeDetailView.as_view(),
        name='employee_detail'
    ),
]