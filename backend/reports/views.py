from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsPortalAdmin
from expenses.models import Expense
from payments.models import Payment

from decimal import Decimal

from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter

from accounts.models import User
from .serializers import EmployeeExpenseReportSerializer

from decimal import Decimal, ROUND_HALF_UP

from django.db.models import Count, Sum, Q, Value, DecimalField
from django.db.models.functions import Coalesce

from django.db.models import (
    Count,
    Sum,
    Q,
    Value,
    DecimalField,
)
from django.db.models.functions import Coalesce, TruncMonth

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from expenses.models import Expense
from accounts.permissions import IsPortalAdmin

from io import BytesIO

from django.http import HttpResponse
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from expenses.models import Expense
from expenses.filters import ExpenseFilter
from accounts.permissions import IsPortalAdmin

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


class EmployeeExpenseReportView(generics.ListAPIView):
    serializer_class = EmployeeExpenseReportSerializer
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    filter_backends = [SearchFilter, OrderingFilter]

    search_fields = [
        "employee_id",
        "full_name",
        "department",
    ]

    ordering_fields = [
        "full_name",
        "employee_id",
        "total_expenses",
        "total_claimed",
        "total_paid",
    ]

    ordering = ["full_name"]

    def get_queryset(self):
        zero_amount = Value(
            Decimal("0.00"),
            output_field=DecimalField(
                max_digits=14,
                decimal_places=2
            )
        )

        queryset = User.objects.filter(
            role=User.Role.EMPLOYEE
        ).annotate(
            total_expenses=Count("expenses"),

            total_claimed=Coalesce(
                Sum("expenses__amount"),
                zero_amount
            ),

            pending_count=Count(
                "expenses",
                filter=Q(expenses__status=Expense.Status.PENDING)
            ),
            pending_amount=Coalesce(
                Sum(
                    "expenses__amount",
                    filter=Q(expenses__status=Expense.Status.PENDING)
                ),
                zero_amount
            ),

            approved_count=Count(
                "expenses",
                filter=Q(expenses__status=Expense.Status.APPROVED)
            ),
            approved_amount=Coalesce(
                Sum(
                    "expenses__amount",
                    filter=Q(expenses__status=Expense.Status.APPROVED)
                ),
                zero_amount
            ),

            rejected_count=Count(
                "expenses",
                filter=Q(expenses__status=Expense.Status.REJECTED)
            ),
            rejected_amount=Coalesce(
                Sum(
                    "expenses__amount",
                    filter=Q(expenses__status=Expense.Status.REJECTED)
                ),
                zero_amount
            ),

            paid_count=Count(
                "expenses",
                filter=Q(expenses__status=Expense.Status.PAID)
            ),
            paid_amount=Coalesce(
                Sum(
                    "expenses__amount",
                    filter=Q(expenses__status=Expense.Status.PAID)
                ),
                zero_amount
            ),
        )

        queryset = queryset.annotate(
            total_paid=Coalesce(
                Sum(
                    "expenses__amount",
                    filter=Q(expenses__status=Expense.Status.PAID)
                ),
                zero_amount
            )
        )

        employee_id = self.request.query_params.get("employee_id")
        department = self.request.query_params.get("department")

        if employee_id:
            queryset = queryset.filter(
                employee_id__iexact=employee_id
            )

        if department:
            queryset = queryset.filter(
                department__icontains=department
            )

        return queryset



class CategoryExpenseReportView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get(self, request):

        zero_amount = Value(
            Decimal("0.00"),
            output_field=DecimalField(
                max_digits=14,
                decimal_places=2
            )
        )

        # Total amount claimed across all expenses
        total_claimed = (
            Expense.objects.aggregate(
                total=Coalesce(
                    Sum("amount"),
                    zero_amount
                )
            )["total"]
        )

        # Group expenses by category
        category_stats = (
            Expense.objects
            .values("category")
            .annotate(
                total_expenses=Count("id"),
                total_amount=Coalesce(
                    Sum("amount"),
                    zero_amount
                ),

                pending_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.PENDING)
                ),
                pending_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.PENDING)
                    ),
                    zero_amount
                ),

                approved_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.APPROVED)
                ),
                approved_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.APPROVED)
                    ),
                    zero_amount
                ),

                rejected_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.REJECTED)
                ),
                rejected_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.REJECTED)
                    ),
                    zero_amount
                ),

                paid_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.PAID)
                ),
                paid_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.PAID)
                    ),
                    zero_amount
                ),
            )
            .order_by("category")
        )

        # Map category codes to their display labels
        category_labels = dict(Expense.Category.choices)

        results = []

        for item in category_stats:

            if total_claimed > 0:
                percentage = (
                    item["total_amount"] / total_claimed * 100
                ).quantize(
                    Decimal("0.01"),
                    rounding=ROUND_HALF_UP
                )
            else:
                percentage = Decimal("0.00")

            results.append({
                "category": item["category"],
                "category_display": category_labels.get(
                    item["category"],
                    item["category"]
                ),
                "total_expenses": item["total_expenses"],
                "total_amount": str(item["total_amount"]),
                "percentage": str(percentage),

                "pending_count": item["pending_count"],
                "pending_amount": str(item["pending_amount"]),

                "approved_count": item["approved_count"],
                "approved_amount": str(item["approved_amount"]),

                "rejected_count": item["rejected_count"],
                "rejected_amount": str(item["rejected_amount"]),

                "paid_count": item["paid_count"],
                "paid_amount": str(item["paid_amount"]),
            })

        return Response({
            "total_categories": len(results),
            "total_claimed_amount": str(total_claimed),
            "results": results
        })


class MonthlyExpenseReportView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get(self, request):

        # Optional year filter
        year = request.query_params.get("year")

        expenses = Expense.objects.all()

        if year:
            try:
                year = int(year)

                if year < 2000 or year > 2100:
                    return Response(
                        {"error": "Please provide a valid year."},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                expenses = expenses.filter(
                    expense_date__year=year
                )

            except ValueError:
                return Response(
                    {"error": "Year must be a valid number."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Calculate total claimed amount for the selected period
        total_claimed = expenses.aggregate(
            total=Coalesce(
                Sum("amount"),
                Value(0),
                output_field=DecimalField(
                    max_digits=14,
                    decimal_places=2
                )
            )
        )["total"]

        # Group expenses by month
        monthly_data = (
            expenses
            .annotate(
                month=TruncMonth("expense_date")
            )
            .values("month")
            .annotate(
                total_expenses=Count("id"),

                total_amount=Coalesce(
                    Sum("amount"),
                    Value(0),
                    output_field=DecimalField(
                        max_digits=14,
                        decimal_places=2
                    )
                ),

                pending_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.PENDING)
                ),

                pending_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.PENDING)
                    ),
                    Value(0),
                    output_field=DecimalField(
                        max_digits=14,
                        decimal_places=2
                    )
                ),

                approved_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.APPROVED)
                ),

                approved_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.APPROVED)
                    ),
                    Value(0),
                    output_field=DecimalField(
                        max_digits=14,
                        decimal_places=2
                    )
                ),

                rejected_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.REJECTED)
                ),

                rejected_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.REJECTED)
                    ),
                    Value(0),
                    output_field=DecimalField(
                        max_digits=14,
                        decimal_places=2
                    )
                ),

                paid_count=Count(
                    "id",
                    filter=Q(status=Expense.Status.PAID)
                ),

                paid_amount=Coalesce(
                    Sum(
                        "amount",
                        filter=Q(status=Expense.Status.PAID)
                    ),
                    Value(0),
                    output_field=DecimalField(
                        max_digits=14,
                        decimal_places=2
                    )
                ),
            )
            .order_by("month")
        )

        results = []

        for item in monthly_data:

            month_date = item["month"]

            results.append({
                "month": month_date.strftime("%Y-%m"),
                "month_display": month_date.strftime("%B %Y"),

                "total_expenses": item["total_expenses"],
                "total_amount": str(item["total_amount"]),

                "pending_count": item["pending_count"],
                "pending_amount": str(item["pending_amount"]),

                "approved_count": item["approved_count"],
                "approved_amount": str(item["approved_amount"]),

                "rejected_count": item["rejected_count"],
                "rejected_amount": str(item["rejected_amount"]),

                "paid_count": item["paid_count"],
                "paid_amount": str(item["paid_amount"]),
            })

        return Response({
            "year": year,
            "total_months": len(results),
            "total_expenses": sum(
                item["total_expenses"] for item in results
            ),
            "total_claimed_amount": str(total_claimed),
            "results": results
        })

class AdminExpenseExcelExportView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get(self, request):

        expenses = get_filtered_expenses(request)

        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Expense Report"

        # Report heading
        worksheet.merge_cells("A1:M1")
        worksheet["A1"] = "EXPENSE MANAGEMENT REPORT"
        worksheet["A1"].font = Font(
            bold=True,
            size=16,
            color="FFFFFF"
        )
        worksheet["A1"].fill = PatternFill(
            start_color="1F2937",
            end_color="1F2937",
            fill_type="solid"
        )
        worksheet["A1"].alignment = Alignment(
            horizontal="center"
        )

        worksheet.merge_cells("A2:M2")
        worksheet["A2"] = (
            f"Generated on: "
            f"{timezone.localtime().strftime('%d-%m-%Y %H:%M')}"
        )

        headers = [
            "Expense ID",
            "Title",
            "Employee Name",
            "Employee ID",
            "Department",
            "Category",
            "Expense Date",
            "Amount (PKR)",
            "Status",
            "Description",
            "Submitted At",
            "Reviewed By",
            "Reviewed At",
        ]

        header_row = 4

        for col_num, header in enumerate(headers, start=1):
            cell = worksheet.cell(
                row=header_row,
                column=col_num,
                value=header
            )

            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="2563EB",
                end_color="2563EB",
                fill_type="solid"
            )
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        # Expense records
        for row_num, expense in enumerate(expenses, start=5):

            worksheet.append([
                expense.id,
                expense.title,
                expense.employee.full_name,
                expense.employee.employee_id or "",
                expense.employee.department or "",
                expense.get_category_display(),
                expense.expense_date.strftime("%d-%m-%Y"),
                float(expense.amount),
                expense.get_status_display(),
                expense.description or "",
                timezone.localtime(
                    expense.created_at
                ).strftime("%d-%m-%Y %H:%M"),
                (
                    expense.reviewed_by.full_name
                    if expense.reviewed_by else ""
                ),
                (
                    timezone.localtime(
                        expense.reviewed_at
                    ).strftime("%d-%m-%Y %H:%M")
                    if expense.reviewed_at else ""
                ),
            ])

        # Column widths
        column_widths = {
            "A": 12,
            "B": 25,
            "C": 25,
            "D": 15,
            "E": 20,
            "F": 18,
            "G": 16,
            "H": 18,
            "I": 15,
            "J": 40,
            "K": 22,
            "L": 25,
            "M": 22,
        }

        for column, width in column_widths.items():
            worksheet.column_dimensions[column].width = width

        worksheet.freeze_panes = "A5"
        worksheet.auto_filter.ref = (
            f"A4:M{worksheet.max_row}"
        )

        # Amount formatting
        for row in worksheet.iter_rows(
            min_row=5,
            min_col=8,
            max_col=8
        ):
            row[0].number_format = '#,##0.00'

        # Generate Excel file in memory
        output = BytesIO()
        workbook.save(output)
        output.seek(0)

        filename = "expense_report.xlsx"

        response = HttpResponse(
            output.getvalue(),
            content_type=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            )
        )

        response["Content-Disposition"] = (
            f'attachment; filename="{filename}"'
        )

        return response

class AdminExpensePDFExportView(APIView):
    permission_classes = [IsAuthenticated, IsPortalAdmin]

    def get(self, request):

        expenses = get_filtered_expenses(request)

        output = BytesIO()

        document = SimpleDocTemplate(
            output,
            pagesize=landscape(A4),
            rightMargin=10 * mm,
            leftMargin=10 * mm,
            topMargin=12 * mm,
            bottomMargin=12 * mm,
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "ReportTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            fontSize=16,
            spaceAfter=8,
        )

        normal_style = ParagraphStyle(
            "SmallText",
            parent=styles["Normal"],
            fontSize=7,
            leading=9,
        )

        elements = []

        elements.append(
            Paragraph(
                "EXPENSE MANAGEMENT REPORT",
                title_style
            )
        )

        generated_at = timezone.localtime().strftime(
            "%d-%m-%Y %H:%M"
        )

        elements.append(
            Paragraph(
                f"Generated on: {generated_at}",
                styles["Normal"]
            )
        )

        elements.append(Spacer(1, 8 * mm))

        # Table headings
        data = [[
            "ID",
            "Title",
            "Employee",
            "Employee ID",
            "Category",
            "Date",
            "Amount (PKR)",
            "Status",
        ]]

        total_amount = 0

        for expense in expenses:

            total_amount += expense.amount

            data.append([
                str(expense.id),
                Paragraph(
                    str(expense.title or ""),
                    normal_style
                ),
                Paragraph(
                    str(expense.employee.full_name or ""),
                    normal_style
                ),
                str(expense.employee.employee_id or ""),
                expense.get_category_display(),
                expense.expense_date.strftime("%d-%m-%Y"),
                f"{expense.amount:,.2f}",
                expense.get_status_display(),
            ])

        # Add summary row
        data.append([
            "",
            "",
            "",
            "",
            "",
            "TOTAL",
            f"{total_amount:,.2f}",
            "",
        ])

        table = Table(
            data,
            repeatRows=1,
            colWidths=[
                12 * mm,
                38 * mm,
                38 * mm,
                25 * mm,
                25 * mm,
                22 * mm,
                27 * mm,
                22 * mm,
            ],
        )

        table.setStyle(TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#1F2937")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, 0),
                8
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.4,
                colors.grey
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "MIDDLE"
            ),
            (
                "FONTSIZE",
                (0, 1),
                (-1, -1),
                7
            ),
            (
                "BACKGROUND",
                (0, -1),
                (-1, -1),
                colors.HexColor("#E5E7EB")
            ),
            (
                "FONTNAME",
                (0, -1),
                (-1, -1),
                "Helvetica-Bold"
            ),
            (
                "ALIGN",
                (6, 1),
                (6, -1),
                "RIGHT"
            ),
        ]))

        elements.append(table)

        document.build(elements)

        output.seek(0)

        response = HttpResponse(
            output.getvalue(),
            content_type="application/pdf"
        )

        response["Content-Disposition"] = (
            'attachment; filename="expense_report.pdf"'
        )

        return response



def get_filtered_expenses(request):
    queryset = (
        Expense.objects
        .select_related("employee", "reviewed_by")
        .all()
        .order_by("-expense_date", "-created_at")
    )

    expense_filter = ExpenseFilter(
        request.GET,
        queryset=queryset
    )

    return expense_filter.qs