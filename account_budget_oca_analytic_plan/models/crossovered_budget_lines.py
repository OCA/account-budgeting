# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CrossoveredBudgetLines(models.Model):
    _inherit = "crossovered.budget.lines"

    # The budget lines are readable by every internal user, but the analytic
    # plans are not: the name of the plan would be read as superuser
    analytic_plan_id = fields.Many2one(
        comodel_name="account.analytic.plan",
        groups="analytic.group_analytic_accounting,account.group_account_user",
    )

    @api.constrains("analytic_account_id", "analytic_plan_id")
    def _check_analytic_account_or_plan(self):
        for line in self:
            if line.analytic_account_id and line.analytic_plan_id:
                raise ValidationError(
                    self.env._(
                        "A budget line cannot be linked to both an analytic "
                        "account and an analytic plan."
                    )
                )

    def _get_analytic_plan_domain(self):
        """Domain of the analytic lines of the analytic plan of the budget
        line and its child plans, on the analytic column of their dimension."""
        self.ensure_one()
        plan = self.analytic_plan_id
        accounts = (
            self.env["account.analytic.account"]
            .with_context(active_test=False)
            .search([("plan_id", "child_of", plan.id)])
        )
        return [(plan._column_name(), "in", accounts.ids)]

    def _get_analytic_plan_entries_domain(self):
        self.ensure_one()
        return self._get_analytic_plan_domain() + [
            ("date", ">=", self.date_from),
            ("date", "<=", self.date_to),
            ("general_account_id", "in", self.general_budget_id.account_ids.ids),
        ]

    @api.depends("analytic_plan_id")
    def _compute_practical_amount(self):
        plan_lines = self.filtered("analytic_plan_id")
        res = super(
            CrossoveredBudgetLines, self - plan_lines
        )._compute_practical_amount()
        for line in plan_lines:
            result = 0.0
            if line.date_from and line.date_to and line.general_budget_id.account_ids:
                data = self.env["account.analytic.line"]._read_group(
                    line._get_analytic_plan_entries_domain(),
                    aggregates=["amount:sum"],
                )
                result = data[0][0] if data else 0.0
            line.practical_amount = result
        return res

    def action_open_budget_entries(self):
        if not self.analytic_plan_id:
            return super().action_open_budget_entries()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "analytic.account_analytic_line_action_entries"
        )
        action["domain"] = self._get_analytic_plan_entries_domain()
        action["context"] = {}
        return action
