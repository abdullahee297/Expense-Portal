
from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Payment(models.Model):

    class PaymentMethod(models.TextChoices):
        CASH = "CASH", "Cash"
        BANK_TRANSFER = "BANK_TRANSFER", "Bank Transfer"
        ONLINE = "ONLINE", "Online Payment"
        CHEQUE = "CHEQUE", "Cheque"
        OTHER = "OTHER", "Other"

    expense = models.OneToOneField(
        "expenses.Expense",
        on_delete=models.PROTECT,
        related_name="payment"
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices
    )

    payment_date = models.DateField()

    reference_number = models.CharField(
        max_length=100,
        blank=True
    )

    remarks = models.TextField(blank=True)

    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="recorded_payments"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Expense #{self.expense_id} - PKR {self.amount}"
