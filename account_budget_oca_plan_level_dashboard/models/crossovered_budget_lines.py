# Copyright 2026 Coopdevs - Quim Rebull
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class CrossoveredBudgetLines(models.Model):
    _inherit = "crossovered.budget.lines"

    @api.constrains("general_budget_id", "crossovered_budget_id")
    def _check_disjoint_budget_positions(self):
        self.crossovered_budget_id._check_disjoint_budget_positions()
