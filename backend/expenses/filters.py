
import django_filters

from .models import Expense


class ExpenseFilter(django_filters.FilterSet):

    employee_id = django_filters.CharFilter(
        field_name="employee__employee_id",
        lookup_expr="iexact"
    )

    employee_name = django_filters.CharFilter(
        field_name="employee__full_name",
        lookup_expr="icontains"
    )

    date_from = django_filters.DateFilter(
        field_name="expense_date",
        lookup_expr="gte"
    )

    date_to = django_filters.DateFilter(
        field_name="expense_date",
        lookup_expr="lte"
    )

    amount_min = django_filters.NumberFilter(
        field_name="amount",
        lookup_expr="gte"
    )

    amount_max = django_filters.NumberFilter(
        field_name="amount",
        lookup_expr="lte"
    )

    class Meta:
        model = Expense
        fields = ["status", "category"]
