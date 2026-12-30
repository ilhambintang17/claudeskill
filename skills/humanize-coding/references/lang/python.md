# Python

Baseline: PEP 8, PEP 20, the project's formatter (black/ruff) and type-checking setup. Google's Python guide when the project follows it.

## How working Python developers write it

- Iterate over things, not indexes: `for user in users`, `for i, user in enumerate(users)`, `for a, b in zip(xs, ys)`.
- Comprehensions for simple map/filter; a plain loop once it needs more than one condition or a side effect.
- `any()`, `all()`, `sum()`, `min(key=...)`, `sorted(key=...)` instead of flag loops.
- Truthiness: `if items:`, `if not name:`. `is None` for None.
- f-strings. `%`-style only in `logging` calls, where lazy formatting is the convention: `log.info("loaded %d rows", n)`.
- `with` for files, locks, connections. `pathlib.Path` for paths.
- `collections.Counter`, `defaultdict`, `itertools`, `functools.cache` before writing your own.
- `@dataclass` (or attrs/pydantic if the project uses it) for plain data; not a class with hand-written `__init__`, `__repr__`, `__eq__`.
- EAFP where it reads better: `try: return cache[k] except KeyError: ...` rather than a separate `if k in cache` check.
- Catch the specific exception. `raise NewError(...) from e` when translating.
- Type hints on public functions; locals usually unannotated.
- Docstrings: public modules, classes and functions. Google's guide exempts functions that are not externally visible, very short and obvious.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `for i in range(len(xs)):` then `xs[i]` | `for x in xs` / `enumerate` |
| `if x == True`, `if len(xs) > 0`, `if x == None` | `if x`, `if xs`, `if x is None` |
| `except Exception as e: print(f"An error occurred: {e}")` | Specific exception, or let it propagate |
| `except: pass` | Never, unless a comment says exactly why |
| Every local annotated: `count: int = 0` | Annotate signatures; locals only when inference fails |
| `typing.List`, `Dict`, `Optional` in 3.10+ code | `list[str]`, `dict[str, int]`, `str | None` (if the project's min version allows) |
| Google-style `Args/Returns` docstring on a private one-liner | Delete |
| `class Config: def __init__(self, a, b, c): self.a = a ...` | `@dataclass` |
| `isinstance` checks on every argument | Trust internal callers; validate at boundaries |
| `if __name__ == "__main__":` demo in a library module | Delete |
| `os.path.join` chains in new code | `Path(base) / "sub" / name` |
| `logging.basicConfig` inside a library | Libraries get `log = logging.getLogger(__name__)` only |
| `print("✅ Done!")` | `log.info(...)` or nothing |
| `self.__private` everywhere | Single underscore; name mangling is rare |

## Logic patterns in Python

| Pattern | How it shows up in Python | Fix |
|---|---|---|
| Guards that can't fail | `isinstance(x, list)` on every argument; `if x is not None` right after `x = SomeClass()`; `hasattr` checks on your own objects | Type hints + mypy/pyright for internal code; validate once at the boundary (pydantic, argparse, request schema) |
| Fallback hides failure | `except Exception: return None` / `return []` / `return {}`; `dict.get(k, {}).get(k2, [])` chains on data that must exist | Let `KeyError`/`requests.HTTPError` propagate, or raise a domain error with `from e` |
| Swallowed errors | `except: pass`, `except Exception as e: logger.error(e)` and carry on | Catch the specific exception you can handle; otherwise remove the try |
| LBYL ladders | `if os.path.exists(p): if os.access(p, os.R_OK): open(p)` (also racy) | EAFP: `try: open(p) except FileNotFoundError:` |
| Premature classes | `class DataProcessor:` with `__init__` storing args and one `process()` method; `Manager`/`Handler` classes with only static methods | A function. Modules are already namespaces |
| ABCs for one implementation | `from abc import ABC` + one subclass | Plain class; `typing.Protocol` at the consumer if a seam is needed |
| Reinvented stdlib | Hand-written chunking, flattening, counting, retry, CSV parsing, arg parsing with `sys.argv` | `itertools.batched`/`chain`, `Counter`, `csv`, `argparse`, `tenacity` if the project has it |
| Config sprawl | `def run(data, verbose=False, debug=False, strict=True, retries=3, timeout=None, logger=None)` with one caller | Keep only what callers pass |
| Mutable default fix applied everywhere | `def f(x, items=None): if items is None: items = []` on functions that never get `items` | Drop the parameter |
| Resource leaks | `f = open(p); data = f.read()` with no close; DB connection never returned to pool | `with` |
| Async misuse | `async def` that never awaits; `asyncio.run` inside a library; blocking `requests` inside `async` code | Sync function, or an async client (`httpx`) |
| Retry around local work | `for attempt in range(3): try: json.loads(...)` | Remove; retry only remote, transient, idempotent calls |
| `__main__` demo | Example calls and prints at the bottom of a module | Delete unless it's a script |

## Writing patterns in Python

| Pattern | How it shows up | Fix |
|---|---|---|
| Docstring on trivial private function | Google-style `Args:/Returns:` on `_is_expired(token, now) -> bool` | Delete; Google's guide exempts short, obvious, non-public functions |
| Docstring restating the signature | `"""Initialize the class."""`, `Args: name (str): The name.` when type hints already say `str` | Say what the signature can't: raised exceptions, units, side effects |
| Narrating comments | `# Loop through users`, `# Return the result` | Delete |
| Section banners | `# ========== HELPER FUNCTIONS ==========` | Delete; split the module if it needs sections |
| Exception messages | `raise ValueError("Error: Invalid input provided!")` | `raise ValueError(f"port must be 1-65535, got {port}")` |
| Logging | `print("✅ Successfully processed!")`; `logger.info(f"...")` | `log = logging.getLogger(__name__)`; `log.info("processed %d rows from %s", n, path)` (lazy `%` formatting is the logging convention) |
| Logging in libraries | `logging.basicConfig(...)` at import time | Libraries never configure logging |
| Type hints as decoration | `count: int = 0`, `result: Dict[str, Any] = {}` on every local | Annotate signatures; let locals infer |
| TODO residue | `# TODO: add error handling`, `# TODO: implement` | Do it, or `# TODO(#123): ...` with a reason |

## Naming

`snake_case` functions and variables, `PascalCase` classes, `UPPER_CASE` constants, `_leading` for internal. Common shorts: `df`, `arr`, `fn`, `cls`, `cfg`, `args`, `kwargs`, `fh`/`f` for file handles, `_` for unused, `k, v` in dict loops. Avoid `camelCase` locals.

## Idioms

```python
counts = Counter(word.lower() for word in words)
by_dept = defaultdict(list)
for e in employees:
    by_dept[e.dept].append(e)

if m := pattern.match(line):
    key, val = m.groups()

first, *rest = parts
latest = max(events, key=attrgetter("ts"), default=None)

with path.open() as f:
    rows = [line.split("\t") for line in f if not line.startswith("#")]
```

## Before / After

More in `../examples.md` §1 (aggregation), §2 (fallback that hides failure), §7 (comments).

### 1. Class that should be a function, LBYL, swallowed error (logic + writing)

**Before**
```python
class CSVFileProcessor:
    """
    A class to process CSV files.
    """

    def __init__(self, file_path: str, delimiter: str = ",", encoding: str = "utf-8", verbose: bool = False):
        """
        Initialize the CSVFileProcessor.

        Args:
            file_path (str): The path to the CSV file.
            delimiter (str): The delimiter used in the CSV file.
            encoding (str): The encoding of the file.
            verbose (bool): Whether to print verbose output.
        """
        self.file_path = file_path
        self.delimiter = delimiter
        self.encoding = encoding
        self.verbose = verbose

    def process(self) -> list:
        """
        Process the CSV file and return the rows.

        Returns:
            list: A list of rows.
        """
        rows = []
        # Check if the file exists
        if os.path.exists(self.file_path):
            try:
                # Open the file and read the rows
                with open(self.file_path, "r", encoding=self.encoding) as f:
                    reader = csv.DictReader(f, delimiter=self.delimiter)
                    for row in reader:
                        rows.append(row)
                if self.verbose:
                    print(f"✅ Successfully processed {len(rows)} rows!")
            except Exception as e:
                print(f"An error occurred: {e}")
        else:
            print("Error: File does not exist!")
        return rows


processor = CSVFileProcessor("users.csv")
users = processor.process()
```

**After**
```python
def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


users = read_rows("users.csv")
```

- Cut: a class whose only job was to hold arguments for one method, three options no caller passed, docstrings that restated parameter names, `os.path.exists` before `open` (racy, and `open` raises anyway), a catch-all that printed and returned an empty list.
- Changed: a missing or unreadable file now raises instead of looking like "zero users". Mention that; callers that relied on `[]` need a decision.
- Added: `newline=""`, which the `csv` docs require for correct handling of quoted newlines.

### 2. Layered validation and defaults (logic)

**Before**
```python
def apply_discount(price, percent):
    if price is None:
        raise ValueError("Price cannot be None")
    if not isinstance(price, (int, float)):
        raise TypeError("Price must be a number")
    if price < 0:
        raise ValueError("Price cannot be negative")
    if percent is None:
        percent = 0
    if not isinstance(percent, (int, float)):
        raise TypeError("Percent must be a number")
    if percent < 0 or percent > 100:
        raise ValueError("Percent must be between 0 and 100")
    discounted_price = price - (price * percent / 100)
    final_price = round(discounted_price, 2)
    return final_price
```

**After**
```python
def apply_discount(price: Decimal, percent: Decimal) -> Decimal:
    if not 0 <= percent <= 100:
        raise ValueError(f"discount must be 0-100, got {percent}")
    return (price * (100 - percent) / 100).quantize(Decimal("0.01"))
```

- Cut: type checks that type hints and the type checker cover, a silent `None → 0` default, intermediate variables.
- Kept: the 0-100 range check (callers pass values from a promo form), rounding to cents.
- Changed: `Decimal` instead of float, since this is money. Only do that if callers already use `Decimal`; otherwise keep floats and `round(..., 2)` and say why it's risky.
- The `price < 0` check goes if prices are validated where products are created; keep it if this function is the boundary.
