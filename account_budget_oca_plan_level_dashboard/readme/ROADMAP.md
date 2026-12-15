- Within a budget, the budgetary positions cannot share financial accounts, or
  the actual amounts would be counted twice. Different budgets can use
  different positions.
- The report covers the project plan, the dimension of the plan levels of
  `account_analytic_plan_level`: the actual amounts are the ones of its
  analytic column, so the budget lines on analytic plans or accounts of other
  dimensions are left out.
- The actual amounts are reported once for every budget whose period covers
  them: the totals across several budgets of the same period add up their
  actual amounts. Filter the report by budget, as the dashboard recommends.
