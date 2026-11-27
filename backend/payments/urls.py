
from django.urls import path
from .views import AdminPaymentCreateView

urlpatterns = [
    path(
        "admin/",
        AdminPaymentCreateView.as_view(),
        name="admin-payment-create"
    ),
]
