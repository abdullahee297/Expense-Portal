from django.urls import path

from .views import (
    EmployeeExpenseListCreateView,
    EmployeeExpenseDetailView,
)

from .views import (
    EmployeeExpenseListCreateView,
    EmployeeExpenseDetailView,
    AdminExpenseListView,
    AdminExpenseDetailView,
)

from .views import AdminExpenseReviewView


urlpatterns = [
    path(
        "",
        EmployeeExpenseListCreateView.as_view(),
        name="employee-expense-list-create"
    ),
    path(
        "<int:pk>/",
        EmployeeExpenseDetailView.as_view(),
        name="employee-expense-detail"
    ),
    path(
        "",
        EmployeeExpenseListCreateView.as_view(),
        name="employee-expense-list-create"
    ),
    path(
        "<int:pk>/",
        EmployeeExpenseDetailView.as_view(),
        name="employee-expense-detail"
    ),
    
    # Admin endpoints
    path(
        "admin/",
        AdminExpenseListView.as_view(),
        name="admin-expense-list"
    ),
    path(
        "admin/<int:pk>/",
        AdminExpenseDetailView.as_view(),
        name="admin-expense-detail"
    ),
    path(
    "admin/<int:pk>/review/",
    AdminExpenseReviewView.as_view(),
    name="admin-expense-review"
),
]