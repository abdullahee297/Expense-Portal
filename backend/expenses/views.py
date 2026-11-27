
from django.db import transaction

from rest_framework import generics, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from rest_framework import generics
from accounts.permissions import IsPortalAdmin

from .models import Expense
from .serializers import (
    ExpenseCreateSerializer,
    ExpenseSerializer,
    ExpenseAttachmentSerializer,
)

from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError
from .serializers import ExpenseApprovalSerializer

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .filters import ExpenseFilter


class EmployeeExpenseListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = ExpenseFilter

    search_fields = ["title", "description"]

    ordering_fields = [
        "created_at",
        "expense_date",
        "amount",
        "status",
    ]

    ordering = ["-created_at"]

    def get_queryset(self):
        user = self.request.user

        if user.role != "EMPLOYEE":
            return Expense.objects.none()

        return (
            Expense.objects
            .filter(employee=user)
            .prefetch_related("attachments")
            .select_related("employee", "reviewed_by")
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return ExpenseCreateSerializer
        return ExpenseSerializer

    # Keep your existing create() method here unchanged.



class EmployeeExpenseDetailView(generics.RetrieveAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role != "EMPLOYEE":
            return Expense.objects.none()

        return (
            Expense.objects
            .filter(employee=user)
            .prefetch_related("attachments")
            .select_related("employee", "reviewed_by")
        )



class AdminExpenseListView(generics.ListAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = ExpenseFilter

    search_fields = [
        "title",
        "description",
        "employee__full_name",
        "employee__employee_id",
    ]

    ordering_fields = [
        "created_at",
        "expense_date",
        "amount",
        "status",
    ]

    ordering = ["-created_at"]

    def get_queryset(self):
        return (
            Expense.objects
            .select_related("employee", "reviewed_by")
            .prefetch_related("attachments")
        )



class AdminExpenseDetailView(generics.RetrieveAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get_queryset(self):
        return (
            Expense.objects
            .select_related(
                "employee",
                "reviewed_by"
            )
            .prefetch_related("attachments")
        )


class AdminExpenseReviewView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def post(self, request, pk):
        serializer = ExpenseApprovalSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        action = serializer.validated_data["action"]
        rejection_reason = serializer.validated_data["rejection_reason"]

        with transaction.atomic():
            try:
                expense = (
                    Expense.objects
                    .select_for_update()
                    .get(pk=pk)
                )
            except Expense.DoesNotExist:
                from rest_framework.exceptions import NotFound
                raise NotFound("Expense not found.")

            if expense.status != Expense.Status.PENDING:
                raise ValidationError(
                    "Only pending expenses can be reviewed."
                )

            expense.reviewed_by = request.user
            expense.reviewed_at = timezone.now()

            if action == "APPROVE":
                expense.status = Expense.Status.APPROVED
                expense.rejection_reason = ""

            elif action == "REJECT":
                expense.status = Expense.Status.REJECTED
                expense.rejection_reason = rejection_reason

            expense.save()

        response_serializer = ExpenseSerializer(
            expense,
            context={"request": request}
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK
        )

