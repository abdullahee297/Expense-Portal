
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Expense(models.Model):

    class Category(models.TextChoices):
        TRAVEL = "TRAVEL", "Travel"
        MEAL = "MEAL", "Meal"
        HOTEL = "HOTEL", "Hotel Rent"
        DISPATCH = "DISPATCH", "Dispatch"
        PROJECT = "PROJECT", "Project"
        OFFICE = "OFFICE", "Office Supplies"
        OTHER = "OTHER", "Other"

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        PAID = "PAID", "Paid"

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="expenses"
    )

    title = models.CharField(max_length=255)

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices
    )

    expense_date = models.DateField()

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_expenses"
    )

    reviewed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    rejection_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["employee", "status"]),
            models.Index(fields=["status", "created_at"]),
            models.Index(fields=["expense_date"]),
        ]

    def __str__(self):
        return f"{self.title} - PKR {self.amount}"


class ExpenseAttachment(models.Model):

    expense = models.ForeignKey(
        Expense,
        on_delete=models.CASCADE,
        related_name="attachments"
    )

    file = models.FileField(
        upload_to="expense_receipts/%Y/%m/"
    )

    original_filename = models.CharField(
        max_length=255,
        blank=True
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attachment for Expense #{self.expense_id}"
