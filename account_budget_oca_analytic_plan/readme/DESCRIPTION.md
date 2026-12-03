This module extends OCA budgets with budget lines by analytic plan, for
instance to budget a business line before its projects and analytic accounts
exist.

## Budget lines by analytic plan

Budget lines can target either an analytic account or an analytic plan. When a
budget line targets an analytic plan, its practical amount is computed from the
analytic lines of all the analytic accounts of that plan and its child plans,
in the analytic column of the dimension (root plan) the plan belongs to. The
**Entries** button of such a budget line opens those analytic lines.

## Budgets of the analytic plans

Analytic plans get a **Budgets** tab and a list view, **Analytic Plans Budget
Overview**, with the totals of the budget lines linked to each plan.

## A plan is not the sum of its child plans

This is intentional: the budget of a plan is the one of its own budget lines,
and the budgets of its child plans, or of the analytic accounts below it, are
**not** added to it.

- The budget of a plan is usually set before its content is known: it is the
  expected amount of the whole branch. When child plans or analytic accounts
  get their own budget lines later, they detail part of that same amount, so
  adding them up would count it twice.
- The actual amount, instead, always covers the whole branch: the practical
  amount of a plan budget line includes the analytic lines of all the analytic
  accounts of its child plans.

So the Analytic Plans Budget Overview shows, for each plan, its own budget
lines only, and the totals of different levels must not be added up. To follow
the budget of the whole hierarchy, with what is already identified below each
plan and what is still pending, use `account_budget_oca_plan_level_dashboard`.
