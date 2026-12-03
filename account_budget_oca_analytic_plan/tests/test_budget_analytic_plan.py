# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from datetime import date

from odoo.exceptions import AccessError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestBudgetAnalyticPlan(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        Plan = cls.env["account.analytic.plan"]
        Account = cls.env["account.analytic.account"]
        cls.project_plan, _other_plans = Plan._get_all_plans()
        cls.area = Plan.create({"name": "Area", "parent_id": cls.project_plan.id})
        cls.sub_area = Plan.create({"name": "Sub Area", "parent_id": cls.area.id})
        cls.other_area = Plan.create(
            {"name": "Other Area", "parent_id": cls.project_plan.id}
        )
        cls.area_account = Account.create({"name": "Area", "plan_id": cls.area.id})
        cls.sub_area_account = Account.create(
            {"name": "Sub Area", "plan_id": cls.sub_area.id}
        )
        cls.other_account = Account.create(
            {"name": "Other Area", "plan_id": cls.other_area.id}
        )
        # A second dimension, with its own analytic column
        cls.department = Plan.create({"name": "Budget Line Departments"})
        cls.department_account = Account.create(
            {"name": "Department", "plan_id": cls.department.id}
        )

        cls.expense_account = cls.env["account.account"].create(
            {"name": "Budget Expenses", "code": "629099", "account_type": "expense"}
        )
        cls.other_expense_account = cls.env["account.account"].create(
            {"name": "Other Expenses", "code": "629098", "account_type": "expense"}
        )
        cls.position = cls.env["account.budget.post"].create(
            {"name": "Expenses", "account_ids": [(6, 0, cls.expense_account.ids)]}
        )
        cls.budget = cls.env["crossovered.budget"].create(
            {
                "name": "Plan Budget",
                "date_from": date(2026, 1, 1),
                "date_to": date(2026, 12, 31),
            }
        )

    def _create_line(self, account, amount, line_date=date(2026, 3, 1), **values):
        return self.env["account.analytic.line"].create(
            {
                "name": "Budget line",
                account.plan_id._column_name(): account.id,
                "amount": amount,
                "date": line_date,
                "general_account_id": self.expense_account.id,
                **values,
            }
        )

    def _create_budget_line(self, **values):
        return self.env["crossovered.budget.lines"].create(
            {
                "crossovered_budget_id": self.budget.id,
                "general_budget_id": self.position.id,
                "date_from": date(2026, 1, 1),
                "date_to": date(2026, 12, 31),
                "planned_amount": -1000.0,
                **values,
            }
        )

    def test_practical_amount_includes_child_plans(self):
        self._create_line(self.area_account, -100.0)
        self._create_line(self.sub_area_account, -40.0)
        self._create_line(self.other_account, -500.0)
        budget_line = self._create_budget_line(analytic_plan_id=self.area.id)
        self.assertAlmostEqual(budget_line.practical_amount, -140.0)

    def test_practical_amount_filters_dates_and_accounts(self):
        self._create_line(self.area_account, -100.0)
        self._create_line(self.area_account, -30.0, line_date=date(2025, 12, 31))
        self._create_line(
            self.area_account,
            -20.0,
            general_account_id=self.other_expense_account.id,
        )
        budget_line = self._create_budget_line(analytic_plan_id=self.area.id)
        self.assertAlmostEqual(budget_line.practical_amount, -100.0)

    def test_practical_amount_of_another_dimension(self):
        self._create_line(self.department_account, -75.0)
        budget_line = self._create_budget_line(analytic_plan_id=self.department.id)
        self.assertAlmostEqual(budget_line.practical_amount, -75.0)

    def test_analytic_account_lines_keep_standard_computation(self):
        self._create_line(self.area_account, -100.0)
        self._create_line(self.sub_area_account, -40.0)
        budget_line = self._create_budget_line(analytic_account_id=self.area_account.id)
        self.assertAlmostEqual(budget_line.practical_amount, -100.0)

    def test_account_and_plan_are_exclusive(self):
        with self.assertRaises(ValidationError):
            self._create_budget_line(
                analytic_account_id=self.area_account.id,
                analytic_plan_id=self.area.id,
            )

    def test_open_entries_of_a_plan_line(self):
        lines = self._create_line(self.area_account, -100.0) + self._create_line(
            self.sub_area_account, -40.0
        )
        self._create_line(self.other_account, -500.0)
        budget_line = self._create_budget_line(analytic_plan_id=self.area.id)
        action = budget_line.action_open_budget_entries()
        self.assertEqual(action["res_model"], "account.analytic.line")
        self.assertEqual(
            self.env["account.analytic.line"].search(action["domain"]), lines
        )

    def test_plan_budget_totals(self):
        self._create_line(self.area_account, -100.0)
        self._create_budget_line(analytic_plan_id=self.area.id)
        self._create_budget_line(analytic_plan_id=self.area.id, planned_amount=-500.0)
        self.assertEqual(self.area.budget_line_count, 2)
        self.assertAlmostEqual(self.area.budget_planned_amount, -1500.0)
        self.assertAlmostEqual(self.area.budget_practical_amount, -200.0)
        action = self.area.action_view_budget_lines()
        self.assertEqual(action["domain"], [("analytic_plan_id", "=", self.area.id)])

    def test_plan_is_hidden_from_users_without_analytic_access(self):
        self._create_line(self.area_account, -100.0)
        budget_line = self._create_budget_line(analytic_plan_id=self.area.id)
        employee = self.env["res.users"].create(
            {
                "name": "Budget employee",
                "login": "budget_employee",
                "groups_id": [(6, 0, self.env.ref("base.group_user").ids)],
            }
        )
        employee_line = budget_line.with_user(employee)

        # The base module lets them read the budget lines, not their plan
        self.assertEqual(
            employee_line.read(["planned_amount"])[0]["planned_amount"], -1000.0
        )
        with self.assertRaises(AccessError):
            employee_line.read(["analytic_plan_id"])
        # Neither the actual amount, even without our module: it needs the
        # budgetary positions, which are restricted to accountants
        account_line = self._create_budget_line(
            analytic_account_id=self.area_account.id
        )
        with self.assertRaises(AccessError):
            account_line.with_user(employee).read(["practical_amount"])
