
from django.db import transaction
from django.utils import timezone

from rest_framework import generics, status
from rest_framework.exceptions import ValidationError, NotFound
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsPortalAdmin
from expenses.models import Expense

from .models import Payment
from .serializers import PaymentSerializer


class AdminPaymentCreateView(generics.CreateAPIView):

    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def create(self, request, *args, **kwargs):

        expense_id = request.data.get("expense")
        payment_method = request.data.get("payment_method")
        payment_date = request.data.get("payment_date")
        reference_number = request.data.get("reference_number", "")
        remarks = request.data.get("remarks", "")

        if not expense_id:
            raise ValidationError({
                "expense": "Expense ID is required."
            })

        with transaction.atomic():

            try:
                expense = (
                    Expense.objects
                    .select_for_update()
                    .get(pk=expense_id)
                )
            except Expense.DoesNotExist:
                raise NotFound("Expense not found.")

            if expense.status != Expense.Status.APPROVED:
                raise ValidationError(
                    "Only approved expenses can be paid."
                )

            if Payment.objects.filter(expense=expense).exists():
                raise ValidationError(
                    "Payment has already been recorded for this expense."
                )

            payment_data = {
                "expense": expense,
                "amount": expense.amount,
                "payment_method": payment_method,
                "payment_date": payment_date,
                "reference_number": reference_number,
                "remarks": remarks,
                "recorded_by": request.user,
            }

            serializer = self.get_serializer(data={
                "payment_method": payment_method,
                "payment_date": payment_date,
                "reference_number": reference_number,
                "remarks": remarks,
            })

            serializer.is_valid(raise_exception=True)

            payment = Payment.objects.create(**payment_data)

            expense.status = Expense.Status.PAID
            expense.save(update_fields=["status", "updated_at"])

        response_serializer = PaymentSerializer(
            payment,
            context={"request": request}
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )
