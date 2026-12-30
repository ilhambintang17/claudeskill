# Logic Patterns

AI tells in what the code *does*, independent of language and formatting. These matter more than naming or comments: they add code to maintain, hide bugs, and are the hardest for a reviewer to spot. Each pattern lists how to recognize it, the fix, and when the pattern is actually fine.

Order of work when rewriting: delete first (dead guards, single-use layers), then make failures visible, then reuse what exists, then simplify control flow.

---

## A. Structure built ahead of need

### 1. Premature abstraction

An interface, abstract base class, factory, strategy, registry or plugin system with exactly one implementation or one caller. OX Security's study calls the broader habit "By-the-Book Fixation": textbook patterns used where the app doesn't need them.

**Before**
```python
class NotificationSender(ABC):
    @abstractmethod
    def send(self, user, msg): ...

class EmailNotificationSender(NotificationSender):
    def send(self, user, msg):
        smtp.send(user.email, msg)

class NotificationSenderFactory:
    @staticmethod
    def create(kind="email"):
        return EmailNotificationSender()

NotificationSenderFactory.create().send(user, msg)
```

**After**
```python
def notify(user, msg):
    smtp.send(user.email, msg)

notify(user, msg)
```

**Keep** when a second implementation exists today, when a test double genuinely needs the seam and the language makes that hard otherwise (Java, C#), or when the project's architecture requires the layer.

### 2. Single-use helpers and constants

A helper called once whose body is shorter than its name, or a module-level constant used in one place with an obvious value. Wrapper functions that only forward their arguments.

**Before**
```js
const DEFAULT_SEPARATOR = ' '
function joinNameParts(first, last) {
  return [first, last].join(DEFAULT_SEPARATOR)
}
function getFullName(user) {
  return joinNameParts(user.firstName, user.lastName)
}
```

**After**
```js
function getFullName(user) {
  return `${user.firstName} ${user.lastName}`
}
```

**Keep** a named constant for magic numbers with meaning (`MAX_RETRIES = 5`, `SECONDS_PER_DAY`), values shared across files, and a helper whose name explains a non-obvious computation.

### 3. Config and options for things that never vary

Parameters, flags and option objects nobody passes. `verbose=False, strict=True, retries=3, timeout=None, logger=None` on an internal function called from one place.

**Fix**: hard-code what is constant, add the parameter when a caller needs it.

### 4. Speculative generality

`version` fields, extension hooks, `**kwargs` passthrough, generic type parameters, "in case we support X later". Code written for requirements nobody stated.

**Fix**: delete. If the user asked for extensibility, build exactly the extension point they named.

### 5. Ceremony layers

Service → Manager → Handler → Processor → Repository, each one method deep, each calling the next. DTOs copied field-for-field into near-identical domain objects.

**Fix**: collapse layers that add no logic. Keep the layers the framework or codebase already uses.

---

## B. Defensive code that defends nothing

### 6. Guards that cannot fail

Null checks on values the type system or the previous line already guarantees, `isinstance` checks on arguments from your own code, `if len(items) > 0` before a loop that handles empty input anyway, `try/except` around code that cannot raise.

**Before**
```python
def total(items: list[Item]) -> Decimal:
    if items is None:
        return Decimal(0)
    if not isinstance(items, list):
        raise TypeError("items must be a list")
    if len(items) == 0:
        return Decimal(0)
    try:
        return sum((i.price for i in items), Decimal(0))
    except Exception:
        return Decimal(0)
```

**After**
```python
def total(items: list[Item]) -> Decimal:
    return sum((i.price for i in items), Decimal(0))
```

**Keep** checks at trust boundaries: request bodies, CLI args, file contents, env vars, third-party API responses, public library entry points.

### 7. Layered re-validation

The same value validated in the controller, again in the service, again in the repository, each with its own error message. OX Security calls a related habit "Over-Specification": handling edge cases unlikely in practice.

**Fix**: validate once where data enters, then trust it. Parse into a type that cannot hold invalid values when the language makes that cheap (dataclass with validation, newtype, value object).

### 8. Fallbacks that hide failure

Returning `None`, `[]`, `{}`, `0`, `""` or a default object when something went wrong, so callers can't tell "nothing found" from "the database is down". Chains like `a or b or c or {}`. Catching a timeout and returning an empty result. Anaconda's deslopping guide calls these guards that hide failures.

**Before**
```python
def fetch_orders(user_id):
    try:
        resp = requests.get(f"{API}/orders/{user_id}", timeout=5)
        return resp.json().get("orders", []) or []
    except Exception:
        return []
```

**After**
```python
def fetch_orders(user_id):
    resp = requests.get(f"{API}/orders/{user_id}", timeout=5)
    resp.raise_for_status()
    return resp.json()["orders"]
```

**Keep** a fallback the product actually specifies (show cached data when offline, default locale when header is missing), and make it visible (log at warning, metric, or a typed result).

### 9. Fake error handling

`catch` that logs and returns success. `catch` that handles one error and silently drops all others. `except Exception as e: print(f"An error occurred: {e}")`. Error handling exists in the code but does not change the outcome.

**Before**
```ts
async function chargeCard(orderId: string) {
  try {
    await stripe.charges.create(params(orderId))
  } catch (error) {
    console.error('Error charging card:', error)
  }
  return { success: true }
}
```

**After**
```ts
async function chargeCard(orderId: string) {
  await stripe.charges.create(params(orderId))
}
```
Or, if the caller needs a result type, return a failure for the failure. Let unknown errors propagate to the layer that can report them.

Note on the evidence: CodeRabbit found AI PRs check for errors *more* often than human PRs, yet still have about twice the error-handling gaps. The tell is generic, swallowed handling, not the amount of it.

### 10. Catch, log, rethrow at every layer

Each layer logs the same error and rethrows it, so one failure prints five stack traces. The Go wiki and reviewers call this double reporting.

**Fix**: handle or return. Log once, where the error is finally handled. Add context while propagating (`fmt.Errorf("load config: %w", err)`, `raise ConfigError(...) from e`).

### 11. Retry, timeout and circuit breakers nobody asked for

Generic retry loops with exponential backoff wrapped around local function calls, file reads, or idempotency-unsafe POSTs.

**Fix**: remove unless the call is remote, transient failures are real, and the operation is safe to repeat. Then use the project's or library's retry, not a hand-rolled loop.

---

## C. Duplication instead of reuse

### 12. Reinventing an existing helper

A new `run_with_timeout`, `slugify`, `retry`, `chunk`, date parser, or HTTP client wrapper when the repo or stdlib already has one. GitClear's data shows copy-pasted lines rising and moved (refactored) lines falling as AI assistants spread.

**Fix**: search the repo before writing a helper (`grep -rn "def slug"`, codegraph, IDE symbol search). Prefer stdlib: `itertools.batched`, `Array.prototype.flatMap`, `slices.Contains`, `Iterator::chunks`.

### 13. Duplicated knowledge

The same regex, magic number, URL, or validation rule copied into two modules. A second copy of a type that already exists.

**Fix**: one definition, imported where needed.

### 14. Re-generating the same code inline

The same 10-line block pasted with small edits in three handlers, often carrying the same bug (OX: "Bugs Déjà-Vu").

**Fix**: extract once there are real repeats, with a name that says what the block is for. Two near-identical copies can stay if they are likely to diverge.

---

## D. Control flow

### 15. Nested conditionals instead of early returns

The happy path indented four levels deep inside `if valid: if user: if user.active:`. C++ Core Guidelines NR.2 explicitly rejects the "single return" rule because it causes this. Go calls the fix "indent error flow".

**Before**
```go
func handle(r *Request) error {
	if r != nil {
		if r.User != nil {
			if r.User.Active {
				return process(r)
			} else {
				return ErrInactive
			}
		} else {
			return ErrNoUser
		}
	}
	return ErrNilRequest
}
```

**After**
```go
func handle(r *Request) error {
	if r.User == nil {
		return ErrNoUser
	}
	if !r.User.Active {
		return ErrInactive
	}
	return process(r)
}
```
(The `r != nil` guard went too: every caller passes a request it constructed. Keep it if the function is a public entry point.)

### 16. Flag variables and manual loops for what a built-in does

`found = False; for x in xs: if ...: found = True; break` instead of `any(...)`. Index loops to build a list. Manual min/max tracking.

### 17. Boolean echo

`if cond: return True else: return False`. `x ? true : false`. `if (flag == true)`.

### 18. Over-general solution for a concrete problem

A generic, recursive, configurable parser for one fixed input format. A state machine for three steps. A rules engine for two `if`s.

### 19. Clever compression

The opposite failure: a chained one-liner that hides three decisions, nested comprehensions, or a reduce that should be a loop. Humans write the obvious version when the clever one costs the reader time.

---

## E. Incomplete or wrong in a convincing way

### 20. Stubs that look finished

Correct signature and return type, body is `# TODO: implement`, `pass`, `return []`, `throw new Error("Not implemented")`, or just a log line. Placeholder values like `"your-api-key-here"`, `example.com`, mock data in production paths.

**Fix**: implement it, or say clearly in the reply that it is unimplemented. Never ship a stub that returns plausible data.

### 21. Hallucinated APIs

Imports of packages, functions or options that don't exist (a `parseJWT` from `jsonwebtoken`, a nonexistent pandas kwarg). The slopsquatting study found about 20% of package suggestions across models pointed to packages that don't exist.

**Fix**: check every import and non-obvious API call against the installed version or docs. Never add a dependency you haven't confirmed exists.

### 22. Fixing the symptom

Patching the caller instead of the function that's wrong, special-casing the failing input, adding a `sleep` to fix a race, editing the test's expected value.

**Fix**: find where the wrong value is produced and fix it there.

### 23. Async, resource and performance slips

Promises not awaited and not caught. `useEffect` subscriptions without cleanup. Files and connections opened without `with`/`defer`/RAII. One query per row in a loop (N+1). Loading a whole table to count it. CodeRabbit measured excessive I/O at roughly 8x the human rate in AI PRs.

### 24. Missing boundary checks while internals are over-checked

The ironic combination: five null checks on internal objects, but no ownership check in the route handler, no size limit on an upload, SQL built with string formatting. CodeRabbit found security issues up to 2.74x more often in AI PRs.

**Fix**: move the checking budget to the boundaries.

---

## F. Scope

### 25. Doing more than asked

A one-line bug fix that also renames variables, reformats the file, adds type hints everywhere, and introduces a logger. OX calls the opposite "Avoidance of Refactors"; both come from not reading the surrounding code.

**Fix**: change what the task needs. Mention other problems instead of fixing them uninvited.

### 26. Demo scaffolding

`if __name__ == "__main__":` blocks with sample calls, `main()` functions that print example output, example usage at the bottom of a library module.

**Fix**: delete unless the file is a script or the user asked for an example.
