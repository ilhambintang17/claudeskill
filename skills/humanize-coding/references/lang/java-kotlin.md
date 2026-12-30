# Java / Kotlin

Baseline: Google Java Style or the project's Checkstyle/Spotless config; Kotlin coding conventions and ktlint/detekt.

## Java: how working developers write it

- Long descriptive names are normal here: `isAuthenticated`, `findActiveOrdersByCustomer`. Don't shorten Java to look like Go.
- Modern Java when the project's version allows: `var` for obvious local types, records for data carriers, switch expressions, pattern matching for `instanceof`, text blocks, `List.of`/`Map.of`.
- Streams for clear pipelines; a for-loop when the stream would need side effects or checked exceptions.
- `Optional` as a return type for "maybe absent", not as a field or parameter.
- Checked exceptions: catch where you can recover; otherwise declare or wrap with context (`throw new UncheckedIOException("read " + path, e)`).
- try-with-resources for anything closeable.
- Javadoc on public API. Google Java Style 7.3.1 exempts simple, obvious methods such as `getFoo()`; AOSP likewise skips trivial getters/setters.
- Interfaces when there are multiple implementations or a framework needs one. Spring projects often require them; follow the project.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `/** Gets the name. @return the name */` on a getter | Delete |
| `UserServiceImpl implements UserService` with one impl, in a codebase that doesn't use that pattern | One class |
| `UserManager`, `UserHelper`, `UserUtil`, `UserHandler` all at once | One place for the logic |
| `catch (Exception e) { e.printStackTrace(); }` | Specific exception, log via the project logger once, or rethrow |
| `catch (Exception e) { log.error("Error", e); throw e; }` at each layer | Handle at one layer |
| `if (obj != null && obj.getX() != null && obj.getX().getY() != null)` everywhere | Fix the model's nullability; `Optional` at the API |
| Builder for a two-field class | Constructor or record |
| `public static final String` constants file for strings used once | Inline |
| `ArrayList<String> list = new ArrayList<String>();` | `List<String> names = new ArrayList<>();` or `var` |
| Hand-written equals/hashCode/toString on a data class | Record (Java 16+) or Lombok if the project uses it |

## Kotlin

- `data class`, `val` by default, expression bodies for one-liners: `fun area() = w * h`.
- Null safety: `?.`, `?:`, `let`; avoid `!!` outside tests.
- Scope functions sparingly: `apply` for configuring, `also` for side effects, `let` for nullable chains. Nested scope functions are an AI tell.
- `when` instead of if-else chains; sealed classes for closed hierarchies.
- Extension functions instead of `Utils` objects.
- Coroutines: `suspend` functions, structured concurrency; no `GlobalScope`.

```kotlin
data class Line(val sku: String, val qty: Int, val price: BigDecimal)

fun total(lines: List<Line>) = lines.sumOf { it.price * it.qty.toBigDecimal() }

val user = repo.find(id) ?: throw NotFoundException("user $id")
```

## Logic patterns in Java / Kotlin

| Pattern | How it shows up | Fix |
|---|---|---|
| Interface + `Impl` for everything | `UserService` + `UserServiceImpl` + `UserServiceFactory` with one implementation | One class, unless the framework or a second impl needs the interface |
| Swallowed checked exceptions | `catch (IOException e) { e.printStackTrace(); }`, `catch (Exception e) { return null; }` | Declare, wrap with context (`UncheckedIOException`), or handle a specific case |
| Log and rethrow at each layer | `log.error("Error", e); throw e;` in controller, service and repository | Handle at one layer (`@ControllerAdvice` in Spring) |
| Null pyramids | `if (a != null) { if (a.getB() != null) { ... } }` | Fix nullability in the model (`@NonNull`, constructor validation); `Optional` as return type |
| `Optional` misuse | `Optional` fields or parameters; `opt.isPresent() ? opt.get() : null` | Return `Optional`; consume with `map`/`orElse`/`orElseThrow` |
| Builders and patterns for small types | Builder for a 2-field class; Strategy for two branches; Visitor for one operation | Constructor/record; `if`/`switch` expression |
| Defensive copies and validation everywhere | `Objects.requireNonNull` on every private method parameter | At public/constructor boundaries only |
| Reinvented library code | Manual string joins, null-safe equals, collection grouping | `String.join`, `Objects.equals`, `Collectors.groupingBy`, Guava/Apache Commons if present |
| Kotlin: `!!` and `lateinit` to dodge nullability | `user!!.name`, `lateinit var` for values that could be constructor params | `?.`/`?:`, constructor injection |
| Kotlin: `GlobalScope.launch` | Fire-and-forget coroutines | Structured concurrency (`viewModelScope`, `coroutineScope`) |
| Spring: field injection, `@Transactional` everywhere | `@Autowired private Foo foo;` | Constructor injection; transactions where you need them |

## Writing patterns in Java / Kotlin

| Pattern | How it shows up | Fix |
|---|---|---|
| Javadoc on getters/setters | `/** Gets the name. @return the name */` | Delete (Google Java Style 7.3.1 exempts simple, obvious methods) |
| Javadoc restating names | `@param userId the user id` | Document constraints, exceptions, side effects instead |
| Class header boilerplate | `/** UserService class. @author AI @version 1.0 */` | Delete unless the project requires headers |
| Exception messages | `throw new RuntimeException("An error occurred!")` | `throw new IllegalStateException("order " + id + " already shipped")` |
| Logging | `System.out.println("Successfully saved!")`; string concatenation in log calls | SLF4J with placeholders: `log.info("saved order {}", id)` |
| Kotlin KDoc on trivial members | `/** The user's name. */ val name: String` | Delete |

## Naming

`camelCase` methods and fields, `PascalCase` types, `UPPER_SNAKE` constants, lowercase packages. Shorts accepted: `e`/`ex` in catch, `i`, `it` (Kotlin lambdas), `sb` for StringBuilder, `conn`, `stmt`, `rs`.

## Before / After

More Java in `../examples.md` §4 (interface + factory for one implementation).

### 1. Java: loops, null pyramids, Optional misuse (logic + surface)

**Before**
```java
/**
 * Gets the list of email addresses of active customers.
 *
 * @param customerList the list of customers
 * @return the list of email addresses
 */
public List<String> getActiveCustomerEmailAddresses(List<Customer> customerList) {
    List<String> emailAddressList = new ArrayList<String>();
    if (customerList != null) {
        for (int i = 0; i < customerList.size(); i++) {
            Customer customer = customerList.get(i);
            if (customer != null) {
                if (customer.isActive() == true) {
                    Optional<String> emailOptional = Optional.ofNullable(customer.getEmail());
                    if (emailOptional.isPresent()) {
                        emailAddressList.add(emailOptional.get());
                    }
                }
            }
        }
    }
    return emailAddressList;
}
```

**After**
```java
public List<String> activeEmails(List<Customer> customers) {
    return customers.stream()
            .filter(Customer::isActive)
            .map(Customer::getEmail)
            .filter(Objects::nonNull)
            .toList();
}
```

- Cut: Javadoc that restated the name, index loop, null checks on a list and elements the caller never passes as null, `Optional` created only to call `isPresent()/get()`.
- Kept: skipping customers without email.
- `toList()` (Java 16+) returns an unmodifiable list; if callers add to the result, use `collect(Collectors.toList())`. If the list really can be null (external input), check once at the boundary.

### 2. Java: exception handling (logic + writing)

**Before**
```java
public Config loadConfig(String filePath) {
    try {
        String content = Files.readString(Path.of(filePath));
        return objectMapper.readValue(content, Config.class);
    } catch (IOException e) {
        System.out.println("Error: Failed to load config file! " + e.getMessage());
        e.printStackTrace();
        return new Config();
    } catch (Exception e) {
        System.out.println("An unexpected error occurred: " + e.getMessage());
        return null;
    }
}
```

**After**
```java
public Config loadConfig(Path path) throws IOException {
    return objectMapper.readValue(path.toFile(), Config.class);
}
```

- Cut: two silent fallbacks (an empty `Config` and `null`) that let the app start with wrong settings, `printStackTrace`, `System.out` for errors.
- Changed: the method now throws; the caller at startup decides (usually: fail fast with a clear message). If callers can't handle checked exceptions, wrap: `throw new UncheckedIOException("load config " + path, e)`.

### 3. Kotlin: `!!`, nested scope functions (surface)

**Before**
```kotlin
fun getUserCity(user: User?): String {
    var cityName: String = "Unknown"
    user?.let { userObj ->
        userObj.address?.let { addressObj ->
            addressObj.city?.let { cityObj ->
                if (cityObj.name!!.isNotEmpty()) {
                    cityName = cityObj.name!!
                }
            }
        }
    }
    return cityName
}
```

**After**
```kotlin
fun userCity(user: User?): String =
    user?.address?.city?.name?.takeIf { it.isNotEmpty() } ?: "Unknown"
```

- Cut: three nested `let`s, a mutable var, `!!` that would crash on a null name.
- Kept: `"Unknown"` for any missing part or an empty name.
