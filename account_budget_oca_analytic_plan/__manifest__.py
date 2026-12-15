# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Budget Lines by Analytic Plan",
    "summary": "Budget lines by analytic plan, before the analytic accounts exist",
    "version": "18.0.1.0.0",
    "category": "Accounting/Analytic",
    "website": "https://github.com/OCA/account-budgeting",
    "author": "Coopdevs, Odoo Community Association (OCA)",
    "maintainers": ["QuiJoQuim"],
    "license": "AGPL-3",
    "development_status": "Beta",
    "depends": ["account_budget_oca"],
    "data": [
        "views/account_budget_views.xml",
        "views/account_analytic_plan_views.xml",
    ],
    "installable": True,
    "application": False,
}
