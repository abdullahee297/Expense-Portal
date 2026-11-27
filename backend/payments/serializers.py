
from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):

    expense_title = serializers.CharField(
        source="expense.title",
        read_only=True
    )

    employee_name = serializers.CharField(
        source="expense.employee.full_name",
        read_only=True
    )

    recorded_by_name = serializers.CharField(
        source="recorded_by.full_name",
        read_only=True
    )

    class Meta:
        model = Payment
        fields = [
            "id",
            "expense",
            "expense_title",
            "employee_name",
            "amount",
            "payment_method",
            "payment_date",
            "reference_number",
            "remarks",
            "recorded_by",
            "recorded_by_name",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "expense",
            "amount",
            "recorded_by",
            "recorded_by_name",
            "created_at",
        ]
