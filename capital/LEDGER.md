# Spending ledger
**The real ledger, [ledger.csv](ledger.csv), is empty.** Nothing has been entered: no money received, authorized or spent is recorded here yet. An empty ledger is not a statement about the company's accounts.

Money entries start with the model trial: its own measured cost will be entered after the run.

## The chain every dollar must show
Money received → authorized for one purpose → spent → deliverable → evidence link → result → next decision. A failed result is entered exactly like a success.

| Column | Meaning |
|---|---|
| `kind` | `received`, `authorized` or `spent` |
| `amount_usd`, `budget_usd`, `variance_usd` | Variance is spent minus budget |
| `category` | One of the nine in [SCENARIOS.md](SCENARIOS.md) |
| `project`, `milestone` | The study or product, and its stage A to F |
| `deliverable`, `evidence_url`, `result` | Needed for every `spent` row |

[check_capital.py](../checks/check_capital.py) refuses a spent row without evidence, a wrong variance, spending above what was authorized, and authorizing more than was received.

## Example with invented numbers
From [ledger_example_INVENTED.csv](ledger_example_INVENTED.csv). **None of this happened.**

| Step | Invented entry |
|---|---|
| Received | $10,000 |
| Authorized | $5,000 for compute, project EXAMPLE-MODEL-1, stage B |
| Spent | $4,600, which is $400 under budget |
| Deliverable | A changed model with file hashes |
| Result | Failed: +1.2 points against a pass mark of 5 |
| Decision | Stage B's rule applies: one more planned round, then stop |

**Never entered here:** investor names, bank details, customer names, salaries of named people, or credentials. [Back to the Observatory](../README.md)
