# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Budget Plan Levels Dashboard",
    "summary": "Budget against actual of the analytic plan hierarchy",
    "version": "18.0.1.0.0",
    "category": "Accounting/Analytic",
    "website": "https://github.com/OCA/account-budgeting",
    "author": "Coopdevs, Odoo Community Association (OCA)",
    "maintainers": ["QuiJoQuim"],
    "license": "AGPL-3",
    "development_status": "Beta",
    "depends": [
        "account_budget_oca_analytic_plan",
        "account_analytic_plan_level_dashboard",
        "account_analytic_plan_level_xlsx",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/account_analytic_budget_report_security.xml",
        "views/account_analytic_budget_report_views.xml",
        "data/dashboards.xml",
    ],
    "demo": ["demo/crossovered_budget_demo.xml"],
    "assets": {
        "web.assets_tests": [
            "account_budget_oca_plan_level_dashboard/static/tests/tours/*.esm.js",
        ],
    },
    "installable": True,
    "application": False,
}
