# YNAB connector

Tried on 1 January 2027 for the list of plans and the transactions. The rest comes from the descriptions of the tools. When a call contradicts this sheet, trust the call and report the difference.

- **Only read**, and only the plans that `budget.plans` names. Never change anything: tell the user what to enter.
- **Always give `plan_id`.** Without it, YNAB reads the user's default plan, which may be another one. `list_plans` gives the identifiers. Never show one to the user.
- **The transactions of a month**: `list_transactions`, with `since_date` and `until_date`. Amounts come as text with their currency, such as `-15.00€`. If `has_more` is true, the list is incomplete.
- **A transfer** has a `transfer_account_name`. Without a category, it is neither an expense nor an income.
- **The categories of the current month**: `list_current_month`. The amount assigned this month is not the amount available, which includes what was left before. To tell whether a due date is covered, look at what is available, and add what was already spent on it.
- **The categories of another month**: `list_category_details`, with `since_month` and `until_month`. It leaves out the empty ones.
- **Requests are limited** to 200 an hour. One call per plan and per question is enough.
