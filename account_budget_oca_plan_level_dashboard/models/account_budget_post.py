# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class AccountBudgetPost(models.Model):
    _inherit = "account.budget.post"

    @api.constrains("account_ids")
    def _check_disjoint_budget_positions(self):
        budgets = self.crossovered_budget_line_ids.crossovered_budget_id
        budgets._check_disjoint_budget_positions()
