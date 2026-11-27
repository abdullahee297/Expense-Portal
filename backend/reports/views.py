
from decimal import Decimal

from django.db.models import Count, Sum, Q

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsPortalAdmin
from expenses.models import Expense
from payments.models import Payment


class AdminDashboardStatsView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get(self, request):

        stats = Expense.objects.aggregate(
            total_expenses=Count("id"),
            total_submitted_amount=Sum("amount"),

            pending_count=Count(
                "id",
                filter=Q(status=Expense.Status.PENDING)
            ),
            pending_amount=Sum(
                "amount",
                filter=Q(status=Expense.Status.PENDING)
            ),

            approved_count=Count(
                "id",
                filter=Q(status=Expense.Status.APPROVED)
            ),
            approved_amount=Sum(
                "amount",
                filter=Q(status=Expense.Status.APPROVED)
            ),

            rejected_count=Count(
                "id",
                filter=Q(status=Expense.Status.REJECTED)
            ),
            rejected_amount=Sum(
                "amount",
                filter=Q(status=Expense.Status.REJECTED)
            ),

            paid_count=Count(
                "id",
                filter=Q(status=Expense.Status.PAID)
            ),
            paid_amount=Sum(
                "amount",
                filter=Q(status=Expense.Status.PAID)
            ),
        )

        actual_paid = Payment.objects.aggregate(
            total=Sum("amount")
        )["total"]

        def money(value):
            return str(value if value is not None else Decimal("0.00"))

        response_data = {
            "total_expenses": stats["total_expenses"],
            "total_submitted_amount": money(
                stats["total_submitted_amount"]
            ),

            "pending": {
                "count": stats["pending_count"],
                "amount": money(stats["pending_amount"]),
            },

            "approved": {
                "count": stats["approved_count"],
                "amount": money(stats["approved_amount"]),
            },

            "rejected": {
                "count": stats["rejected_count"],
                "amount": money(stats["rejected_amount"]),
            },

            "paid": {
                "count": stats["paid_count"],
                "amount": money(stats["paid_amount"]),
            },

            "total_paid_amount": money(actual_paid),
        }

        return Response(response_data)
