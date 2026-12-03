Budgets are usually prepared top-down: the revenue and expenses expected from
each business line are known before the projects that will bring them exist.
As the year goes by, projects are sold and budgeted, and the management needs
to know at any time, for each line of the analytic plan hierarchy, how much of
its budget is already identified in projects, how much is still pending, and
how the actual amounts compare with both.

The budgets of `account_budget_oca` are set on analytic accounts and are
reviewed one budget line at a time, which answers none of these questions. With
`account_budget_oca_analytic_plan`, a budget line can target a whole analytic
plan; this module reads those lines as envelopes to be filled by the budgets of
the projects below them, and compares budget and actual amounts month by month
over the whole hierarchy, in a pivot and a dashboard.
