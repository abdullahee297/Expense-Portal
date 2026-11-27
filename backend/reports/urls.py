
from django.urls import path

from .views import (
    AdminDashboardStatsView,
    EmployeeExpenseReportView,
    CategoryExpenseReportView,
    MonthlyExpenseReportView,
    AdminExpenseExcelExportView,
    AdminExpensePDFExportView,
)

urlpatterns = [
    path(
        "admin/dashboard/",
        AdminDashboardStatsView.as_view(),
        name="admin-dashboard-stats"
    ),
    path(
        "admin/employee-expenses/",
        EmployeeExpenseReportView.as_view(),
        name="admin-employee-expense-report"
    ),
    path(
        "admin/category-expenses/",
        CategoryExpenseReportView.as_view(),
        name="admin-category-expense-report"
    ),

    path(
        "admin/monthly-expenses/",
        MonthlyExpenseReportView.as_view(),
        name="admin-monthly-expense-report" 
    ),

    path(
     "admin/export/excel/",
        AdminExpenseExcelExportView.as_view(),
        name="admin-expense-export-excel"
    ),

    path(
        "admin/export/pdf/",
        AdminExpensePDFExportView.as_view(),
        name="admin-expense-export-pdf"
    ),


]
