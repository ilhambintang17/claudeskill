# Shell and SQL

## Bash / POSIX shell

Baseline: ShellCheck, Google's Shell Style Guide.

**How people write it**
- `#!/usr/bin/env bash` and `set -euo pipefail` for scripts (know its gotchas; some teams avoid `-e`).
- Quote every expansion: `"$var"`, `"${arr[@]}"`.
- `[[ ]]` in bash, `$( )` not backticks, `${VAR:-default}`.
- `die() { echo "error: $*" >&2; exit 1; }` style helpers; errors to stderr.
- Lowercase locals, `UPPER_CASE` for exported env and constants, `local` in functions.
- Short names are normal: `f`, `dir`, `tmp`, `ret`, `pid`.

**AI tells**
| Tell | Fix |
|---|---|
| `echo "✅ Step 1: Checking dependencies..."` banners | Quiet by default; `-v` flag if needed |
| A function per three-line step, plus `main "$@"` for a 20-line script | Straight-line script |
| `if [ $? -eq 0 ]; then` after a command | `if cmd; then` |
| Unquoted `$var` | Quote |
| Checking for tools that are always present (`command -v ls`) | Check only real optional deps |
| `cat file | grep x` | `grep x file` |
| Colored output codes with no TTY check | Drop or check `[[ -t 1 ]]` |

## SQL

**How people write it**
- Explicit `JOIN ... ON`, short table aliases (`u`, `o`), CTEs for multi-step logic, window functions instead of correlated subqueries where clearer.
- Lowercase or uppercase keywords per project; be consistent within a file.
- Select the columns you need; `SELECT *` fine in ad-hoc queries, not in application code.
- Parameters (`$1`, `?`, `:name`), never string interpolation.
- `RETURNING` (Postgres) instead of a second select.

**AI tells**
| Tell | Fix |
|---|---|
| `-- Select all users from the users table` | Delete |
| CTE per trivial step (`WITH step1 AS (...), step2 AS (...)`) | Fold simple ones |
| Aliases like `user_table_alias` | `u` |
| `COALESCE` on columns that are `NOT NULL` | Remove |
| One query per id inside an application loop | One query with `IN`/`ANY` or a join |

```sql
WITH monthly AS (
    SELECT date_trunc('month', created_at) AS month, sum(amount) AS revenue
    FROM orders
    WHERE created_at >= now() - interval '1 year'
    GROUP BY 1
)
SELECT month, revenue, revenue - lag(revenue) OVER (ORDER BY month) AS delta
FROM monthly
ORDER BY month;
```

## Logic patterns in shell and SQL

| Pattern | How it shows up | Fix |
|---|---|---|
| Re-checking what `set -e` handles | `cmd; if [ $? -ne 0 ]; then echo "failed"; exit 1; fi` after every line | `set -euo pipefail`; `cmd || die "..."` only where a message helps |
| Checking for always-present tools | `command -v ls`, `command -v git` on a deploy box | Check only optional dependencies |
| Functions for each line | `check_deps() {...}; pull() {...}; build() {...}; main() {...}` in a 15-line script | Straight-line script |
| Unsafe word splitting | Unquoted `$var`, `for f in $(ls)` | Quote; `for f in *.log` |
| Temp files without cleanup | `mktemp` with no `trap` | `trap 'rm -f "$tmp"' EXIT` |
| SQL: CTE per trivial step | `WITH all_rows AS (SELECT * FROM t), filtered AS (...)` | One query; CTEs for real multi-step logic |
| SQL: `COALESCE`/`DISTINCT` defensively | `COALESCE` on `NOT NULL` columns, `DISTINCT` to hide a bad join | Fix the join; drop no-op functions |
| SQL: application-side loops | One query per id | `WHERE id = ANY($1)` or a join |

## Writing patterns in shell and SQL

| Pattern | How it shows up | Fix |
|---|---|---|
| Banners and emoji | `echo "🚀 Starting..."`, `# =====` headers, `# Step 1:` | Quiet scripts; `-v` flag for verbose |
| Errors to stdout | `echo "Error: ..."` | `echo "error: ..." >&2` |
| SQL narrating comments | `-- Select all users from the users table` | Delete; comment business rules ("excludes test accounts, see #88") |
| Over-long aliases | `user_table_alias`, `total_amount_sum` | `u`, `total` |

## Before / After

### 1. Bash: banner script (writing + logic)

**Before**
```bash
#!/bin/bash

# ============================================
# Deployment Script
# This script deploys the application
# ============================================

echo "🚀 Starting deployment process..."

# Step 1: Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Error: git is not installed!"
    exit 1
fi

# Step 2: Pull latest changes
echo "📥 Pulling latest changes..."
git pull origin main
if [ $? -eq 0 ]; then
    echo "✅ Successfully pulled latest changes!"
else
    echo "❌ Error: Failed to pull changes!"
    exit 1
fi

# Step 3: Build the application
echo "🔨 Building application..."
npm run build
if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

echo "🎉 Deployment completed successfully!"
```

**After**
```bash
#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
git pull --ff-only origin main
npm ci
npm run build
```

- Cut: banners, emoji, `$?` checks that `set -e` already does, a check for git on a machine that deploys with git.
- Changed: `--ff-only` so a diverged branch fails instead of creating a merge commit on the server, and `npm ci` for a reproducible install. Mention both; they change behavior.

### 2. SQL: one CTE per trivial step (writing + logic)

**Before**
```sql
-- Get all orders from the orders table
WITH all_orders AS (
    SELECT * FROM orders
),
-- Filter only completed orders
completed_orders AS (
    SELECT * FROM all_orders WHERE status = 'completed'
),
-- Calculate total per customer
customer_totals AS (
    SELECT customer_id, SUM(COALESCE(amount, 0)) AS total_amount_sum
    FROM completed_orders
    GROUP BY customer_id
)
-- Select the final results
SELECT * FROM customer_totals ORDER BY total_amount_sum DESC;
```

**After**
```sql
SELECT customer_id, sum(amount) AS total
FROM orders
WHERE status = 'completed'
GROUP BY customer_id
ORDER BY total DESC;
```

- Cut: CTEs that only rename or filter, narrating comments, `SELECT *`, `COALESCE` inside `SUM` (`sum` already skips NULLs).
- Watch: if every amount for a customer is NULL, `sum` returns NULL where the old query returned 0. Keep `coalesce(sum(amount), 0)` if callers depend on that.
- Renamed output column `total_amount_sum` → `total`; keep the old name if a report reads it.
