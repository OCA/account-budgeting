The budgets of `account_budget_oca` are set on analytic accounts. When a year
is budgeted, the revenue and expenses of a business line are often known before
its projects, and therefore their analytic accounts, exist: the budget has to
wait, use placeholder accounts, or be kept outside Odoo.

This module lets a budget line target an analytic plan instead, so the budget
is prepared at the level that is known when it is made, and its actual amount
gathers all the analytic accounts that are later created below that plan.

A classic example: many companies build their yearly budget by setting how
much each business line has to sell for the accounts of the year to balance.
They do not know yet which projects will come, but they know that, to meet the
budget, the *Consulting* line has to sell 300,000. With this module that
amount is budgeted on the *Consulting* analytic plan; as projects are sold
during the year, their analytic accounts are created below that plan, and
their revenue counts towards that same budget line.
