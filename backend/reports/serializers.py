
from rest_framework import serializers


class EmployeeExpenseReportSerializer(serializers.Serializer):
    employee_id = serializers.CharField(allow_null=True)
    employee_name = serializers.CharField()
    department = serializers.CharField(allow_null=True)

    total_expenses = serializers.IntegerField()
    total_claimed = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    pending_count = serializers.IntegerField()
    pending_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    approved_count = serializers.IntegerField()
    approved_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    rejected_count = serializers.IntegerField()
    rejected_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    paid_count = serializers.IntegerField()
    paid_amount = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )

    total_paid = serializers.DecimalField(
        max_digits=14,
        decimal_places=2
    )
