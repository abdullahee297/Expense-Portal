
from pathlib import Path

from rest_framework import serializers

from .models import Expense, ExpenseAttachment



class ExpenseAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExpenseAttachment
        fields = [
            "id",
            "file",
            "original_filename",
            "uploaded_at",
        ]
        read_only_fields = [
            "id",
            "original_filename",
            "uploaded_at",
        ]

    def validate_file(self, value):
        allowed_extensions = [".pdf", ".jpg", ".jpeg", ".png"]
        max_size = 5 * 1024 * 1024  # 5 MB

        extension = Path(value.name).suffix.lower()

        if extension not in allowed_extensions:
            raise serializers.ValidationError(
                "Only PDF, JPG, JPEG and PNG files are allowed."
            )

        if value.size > max_size:
            raise serializers.ValidationError(
                "Each receipt must be 5 MB or smaller."
            )

        return value


class ExpenseCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Expense
        fields = [
            "id",
            "title",
            "amount",
            "category",
            "expense_date",
            "description",
            "status",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "status",
            "created_at",
        ]

    def validate_title(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Expense title cannot be empty."
            )

        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Expense amount must be greater than zero."
            )

        return value

    def validate(self, attrs):
        request = self.context.get("request")

        if request and request.user.role != "EMPLOYEE":
            raise serializers.ValidationError(
                "Only employees can submit expense claims."
            )

        return attrs

    def create(self, validated_data):
        request = self.context["request"]

        return Expense.objects.create(
            employee=request.user,
            **validated_data
        )


class ExpenseSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(
        source="employee.full_name",
        read_only=True
    )

    employee_id = serializers.CharField(
        source="employee.employee_id",
        read_only=True
    )

    attachments = ExpenseAttachmentSerializer(
        many=True,
        read_only=True
    )

    reviewed_by_name = serializers.CharField(
        source="reviewed_by.full_name",
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = Expense
        fields = [
            "id",
            "employee",
            "employee_name",
            "employee_id",
            "title",
            "amount",
            "category",
            "expense_date",
            "description",
            "status",
            "reviewed_by",
            "reviewed_by_name",
            "reviewed_at",
            "rejection_reason",
            "attachments",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class ExpenseApprovalSerializer(serializers.Serializer):
    action = serializers.ChoiceField(
        choices=["APPROVE", "REJECT"]
    )
    rejection_reason = serializers.CharField(
        required=False,
        allow_blank=True
    )

    def validate(self, attrs):
        action = attrs["action"]
        reason = attrs.get("rejection_reason", "").strip()

        if action == "REJECT" and not reason:
            raise serializers.ValidationError({
                "rejection_reason": "A rejection reason is required."
            })

        if action == "APPROVE" and reason:
            raise serializers.ValidationError({
                "rejection_reason": "A rejection reason is not required for approval."
            })

        attrs["rejection_reason"] = reason
        return attrs
    