# Before / After Examples

Each example says what was **cut** (logic, writing, surface) and what was **kept** on purpose. A rewrite that loses a kept item is wrong, however clean it looks.

## Index by language

| Language | Here | More in `lang/` |
|---|---|---|
| Python | §1 aggregation, §2 hidden fallback, §7 comments | `python.md`: class that should be a function, layered validation |
| TypeScript / JavaScript | §3 fetch with fake error handling | `javascript-typescript.md`: React effect + states, Node callback + unawaited promise |
| Java | §4 interface + factory for one impl | `java-kotlin.md`: stream vs null pyramid, swallowed exceptions |
| Kotlin | — | `java-kotlin.md`: `!!` and nested `let` |
| Go | §5 nested HTTP handler | `go.md`: one-impl interface, log-and-return |
| Rust | §6 unwrap and clone | `rust.md`: manual loops/match, stringly errors |
| C++ | — | `cpp.md`: ceremony class, catch-all lookup, manual FILE* |
| C | — | `cpp.md` §4: nested cleanup vs `goto` |
| C# | — | `csharp.md`: catch + `throw ex` + doc noise, manual LINQ |
| PHP | — | `php.md`: getters + isset chains, Laravel controller |
| Bash / SQL | — | `shell-sql.md`: banner deploy script, CTE per step |
| Commit, reply text | §8, §9 | — |

The C++, C, Go, Rust and Node "after" snippets were compile/run-checked (g++ -std=c++20, gcc -std=c99, go vet, rustc, node) when written.

---

## 1. Python: aggregation (logic + writing)

**Before**
```python
def process_user_data_and_calculate_statistics(user_data_list):
    """
    Process the user data list and calculate statistics.

    Args:
        user_data_list: A list of user data objects

    Returns:
        A dictionary containing the calculated statistics
    """
    # Initialize result dictionary
    result_dictionary = {}
    total_age_counter = 0
    user_count = 0

    # Iterate through each user in the user data list
    for user_data_object in user_data_list:
        # Check if the user is active
        if user_data_object['is_active'] == True:
            total_age_counter = total_age_counter + user_data_object['age']
            user_count = user_count + 1

    # Calculate the average age
    if user_count > 0:
        average_age = total_age_counter / user_count
    else:
        average_age = 0

    result_dictionary['average_age'] = average_age
    result_dictionary['total_users'] = user_count
    return result_dictionary
```

**After**
```python
def active_user_stats(users):
    active = [u for u in users if u['is_active']]
    avg = sum(u['age'] for u in active) / len(active) if active else 0
    return {'average_age': avg, 'total_users': len(active)}
```

- Cut: narrating comments, docstring that restated the name, accumulator loop, `== True`.
- Kept: dict keys `average_age` and `total_users` (callers read them), `0` for no active users.
- Renamed the function only because it was internal; if it were imported elsewhere, keep the old name.

---

## 2. Python: fallback that hides failure (logic)

**Before**
```python
def get_exchange_rate(currency):
    try:
        response = requests.get(f"{RATES_URL}/{currency}", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data and "rate" in data:
                return float(data["rate"])
            else:
                logger.warning("Rate not found in response")
                return 1.0
        else:
            logger.error(f"Failed to fetch rate: {response.status_code}")
            return 1.0
    except Exception as e:
        logger.error(f"An error occurred while fetching exchange rate: {e}")
        return 1.0
```

**After**
```python
def get_exchange_rate(currency):
    resp = requests.get(f"{RATES_URL}/{currency}", timeout=10)
    resp.raise_for_status()
    return float(resp.json()["rate"])
```

- Cut: three paths that returned `1.0`, which silently priced foreign orders at par. That is a behavior change, so say it in the reply: callers now get an exception and must decide.
- If the product really wants a fallback, keep one, explicit and visible: `except requests.RequestException: log.warning("rates unavailable for %s, using cached", currency); return cache[currency]`.

---

## 3. TypeScript: fake error handling + chat residue (logic + writing)

**Before**
```ts
/**
 * Fetches user data from the API.
 * @param userId - The ID of the user to fetch
 * @returns The user data or null if an error occurs
 */
async function fetchUserDataFromAPI(userId: string): Promise<User | null> {
  try {
    // Make the API request
    const apiResponse = await fetch(`/api/users/${userId}`);

    // Check if the response was successful
    if (!apiResponse.ok) {
      throw new Error(`HTTP error! status: ${apiResponse.status}`);
    }

    // Parse and return the JSON data
    const userData: User = await apiResponse.json();
    return userData;
  } catch (error) {
    console.error('Error fetching user data:', error);
    return null;
  }
}
```

**After**
```ts
async function fetchUser(id: string): Promise<User> {
  const res = await fetch(`/api/users/${id}`)
  if (!res.ok) throw new Error(`GET /api/users/${id}: ${res.status}`)
  return res.json()
}
```

- Cut: the catch that turned every failure into `null`, narrating comments, the JSDoc that repeated the types.
- Changed: return type, so every caller must be updated. If callers rely on `null` for 404, keep that one case: `if (res.status === 404) return null`.
- Semicolons dropped only because the project style has none; follow the project.

---

## 4. Java: ceremony for one implementation (logic)

**Before**
```java
public interface DiscountCalculator {
    BigDecimal calculateDiscount(Order order);
}

public class DefaultDiscountCalculatorImpl implements DiscountCalculator {
    private static final BigDecimal DISCOUNT_THRESHOLD = new BigDecimal("100");
    private static final BigDecimal DISCOUNT_RATE = new BigDecimal("0.10");

    /**
     * Calculates the discount for the given order.
     * @param order the order
     * @return the discount
     */
    @Override
    public BigDecimal calculateDiscount(Order order) {
        if (order == null) {
            throw new IllegalArgumentException("Order cannot be null");
        }
        if (order.getTotal() == null) {
            return BigDecimal.ZERO;
        }
        if (order.getTotal().compareTo(DISCOUNT_THRESHOLD) > 0) {
            return order.getTotal().multiply(DISCOUNT_RATE);
        }
        return BigDecimal.ZERO;
    }
}

public class DiscountCalculatorFactory {
    public static DiscountCalculator create() {
        return new DefaultDiscountCalculatorImpl();
    }
}
```

**After**
```java
final class Discounts {
    // Marketing's rule: 10% off orders strictly above 100.
    private static final BigDecimal THRESHOLD = new BigDecimal("100");
    private static final BigDecimal RATE = new BigDecimal("0.10");

    static BigDecimal forOrder(Order order) {
        BigDecimal total = order.getTotal();
        return total.compareTo(THRESHOLD) > 0 ? total.multiply(RATE) : BigDecimal.ZERO;
    }
}
```

- Cut: interface, `Impl`, factory, Javadoc that said nothing, null checks on order and total. This assumes the domain model guarantees both are non-null (e.g. `@NonNull` fields, validated on creation); if it doesn't, keep the total check.
- Kept: the named constants (they carry business meaning) and a why-comment about the rule.
- Keep the interface instead if Spring wires it or a second pricing strategy exists.

---

## 5. Go: nesting, logging and error strings (logic + writing)

**Before**
```go
func (h *UserHandler) HandleGetUserRequest(w http.ResponseWriter, r *http.Request) {
	userID := r.URL.Query().Get("id")
	if userID != "" {
		user, err := h.userService.GetUserByID(r.Context(), userID)
		if err == nil {
			if user != nil {
				w.Header().Set("Content-Type", "application/json")
				json.NewEncoder(w).Encode(user)
			} else {
				log.Printf("User not found: %s", userID)
				http.Error(w, "User not found!", http.StatusNotFound)
			}
		} else {
			log.Printf("Error: Failed to get user: %v", err)
			http.Error(w, "An error occurred", http.StatusInternalServerError)
		}
	} else {
		http.Error(w, "User ID is required.", http.StatusBadRequest)
	}
}
```

**After**
```go
func (h *Handler) GetUser(w http.ResponseWriter, r *http.Request) {
	id := r.URL.Query().Get("id")
	if id == "" {
		http.Error(w, "missing id", http.StatusBadRequest)
		return
	}
	u, err := h.users.Get(r.Context(), id)
	if errors.Is(err, ErrNotFound) {
		http.NotFound(w, r)
		return
	}
	if err != nil {
		log.Printf("get user %s: %v", id, err)
		http.Error(w, "internal error", http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(u)
}
```

- Cut: pyramid nesting, the redundant `HandleXRequest` naming, capitalized and exclamatory messages.
- Kept: the 400 / 404 / 500 split and logging of the unexpected error (once, here, where it's handled).
- Assumes the service returns `ErrNotFound` instead of `nil, nil`; if it doesn't, keep the nil check.
- Route registration must be updated for the new method name.

---

## 6. Rust: unwrap and clone (surface + logic)

**Before**
```rust
fn read_config_file(file_path: String) -> Config {
    // Read the file contents
    let file_contents = std::fs::read_to_string(file_path.clone()).unwrap();
    // Parse the TOML
    let parsed_config: Config = toml::from_str(&file_contents.clone()).unwrap();
    return parsed_config;
}
```

**After**
```rust
fn read_config(path: &Path) -> anyhow::Result<Config> {
    let text = fs::read_to_string(path)
        .with_context(|| format!("read {}", path.display()))?;
    Ok(toml::from_str(&text)?)
}
```

- Cut: panics on missing file, two pointless clones, `return` at the tail, narrating comments.
- Changed: signature (now fallible, borrows a path). Callers must handle the `Result`.

---

## 7. Comments: what stays (writing)

**Before**
```python
# Loop through the retries
for attempt in range(3):
    # Try to send the request
    resp = session.post(url, json=body)
    # Check if rate limited
    if resp.status_code == 429:
        # Wait before retrying
        time.sleep(2 ** attempt)
        continue
    break
# Updated: added retry logic for rate limiting
```

**After**
```python
# The partner API rate-limits bursts with 429 but accepts the same
# request a few seconds later; it is idempotent on `request_id`.
for attempt in range(3):
    resp = session.post(url, json=body)
    if resp.status_code != 429:
        break
    time.sleep(2 ** attempt)
```

- Cut: four narrating comments and the changelog comment.
- Added: the one comment a reviewer needs, the reason retrying a POST is safe here.

---

## 8. Commit message (writing)

**Before**
```
Refactor: Improve code quality and enhance error handling

- Refactored the payment module for better readability and maintainability
- Added comprehensive error handling to ensure robustness
- Updated tests
```

**After**
```
payments: stop marking failed charges as paid

charge() caught every Stripe error, logged it, and returned success,
so declined cards produced paid orders. Let StripeError propagate and
map CardError to a 402 in the API layer.
```

---

## 9. Reply around the code (writing)

**Before**
> Here's the improved, human-like version of your code! I've made several enhancements to make it cleaner, more efficient, and more maintainable:
> - Removed unnecessary comments
> - Simplified the logic
> - Improved variable names
>
> [code]
>
> Let me know if you'd like any further modifications!

**After**
> [code]
>
> `get_exchange_rate` now raises on network or HTTP errors instead of returning 1.0. The checkout path calls it without a try, so a rates outage will now fail checkout instead of charging at par; tell me if you'd rather fall back to the cached rate.
