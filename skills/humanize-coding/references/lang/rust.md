# Rust

Baseline: rustfmt, clippy (default lints at least), Rust API Guidelines for libraries.

## How working Rust developers write it

- `?` for propagation. Libraries define error enums (often with `thiserror`); applications use `anyhow`/`eyre` with `.context("...")`.
- `unwrap()` is fine in tests, examples, and where an invariant makes failure a bug (BurntSushi's "Using unwrap() in Rust is Okay"); prefer `expect("why this can't fail")` there. Not on user input, I/O or parsing in non-test code.
- Iterators: `iter().filter().map().collect()`, `sum`, `any`, `find`, `position`. A `for` loop when the body has side effects or early returns that would make the chain awkward.
- `match` on enums, `if let` / `let else` for one pattern.
- Borrow instead of clone; `&str` and `&[T]` parameters; `impl Into<String>` or `impl AsRef<Path>` at public boundaries only when it helps callers.
- Newtypes and enums to make invalid states unrepresentable instead of runtime checks.
- `#[derive(Debug, Clone, PartialEq)]` as needed, not every derive by default.
- Doc comments `///` on public items, with an example for library APIs.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `.unwrap()` on I/O, parse, network results | `?` with context |
| `.clone()` to get past the borrow checker everywhere | Restructure borrows; clone only what's needed |
| `for i in 0..v.len() { v[i] ... }` | `for x in &v` / `iter().enumerate()` |
| `match opt { Some(x) => Some(f(x)), None => None }` | `opt.map(f)` |
| `if x.is_some() { let y = x.unwrap(); ... }` | `if let Some(y) = x` |
| `Box<dyn Trait>` with one implementor | Concrete type or generic |
| `Result<T, String>` in a library | Error enum |
| `Rc<RefCell<...>>` everywhere | Ownership redesign; it's rarely needed |
| `return x;` at the end of a function | Tail expression `x` |
| `println!("Error: {}", e)` then continue | Propagate |
| `#[allow(dead_code)]`, `#[allow(unused)]` sprinkled to silence warnings | Delete the dead code |

## Logic patterns in Rust

| Pattern | How it shows up | Fix |
|---|---|---|
| `unwrap` on fallible input | `.unwrap()` on parse, I/O, network in non-test code | `?` with context; `expect("reason")` only for real invariants |
| Swallowed `Result` | `let _ = file.write_all(..)`; `if let Ok(x) = ... {}` with no else | Propagate or handle the error case |
| Clone to appease the borrow checker | `.clone()` on whole structs, `to_string()` everywhere | Borrow (`&str`, `&[T]`), restructure ownership, clone only the field |
| `Rc<RefCell<T>>` / `Arc<Mutex<T>>` by default | Shared mutable state for data with one owner | Single ownership, pass `&mut`; channels for cross-thread work |
| Trait objects for one type | `Box<dyn Storage>` with one implementor | Concrete type or generic parameter |
| Stringly errors | `Result<T, String>`, `Box<dyn Error>` in a library API | Error enum (`thiserror`); `anyhow` in binaries |
| Runtime checks the type system could enforce | `if id < 0` on an `i64` that should be a newtype; `Option` fields always `Some` | Newtypes, enums, non-`Option` fields |
| Manual loops | Index loops, push in a loop, flag variables | Iterator adapters; `any`, `position`, `find_map` |
| Premature `unsafe` or lifetimes | `unsafe` for performance without measurement; explicit lifetimes elision already handles | Safe code; let elision work |
| `#[allow(...)]` to silence clippy | `#[allow(dead_code, unused)]` at the top of a file | Fix or delete the code |

## Writing patterns in Rust

| Pattern | How it shows up | Fix |
|---|---|---|
| Doc comments on private trivial fns | `/// Returns the length of the vector` | Delete; keep `///` with examples on public items |
| Error messages | `"Error: Failed to parse port!"` | Lowercase, no prefix or `!`: `"invalid port {s:?}"`; the `Display` chain adds context |
| Panic messages | `.expect("Failed")` | Say why it can't fail: `.expect("regex is a valid literal")` |
| Logs | `println!("✅ Done!")` in library code | `tracing::info!(path = %p.display(), "loaded config")`; no prints in libraries |

## Naming

`snake_case` functions/variables/modules, `PascalCase` types/traits, `SCREAMING_SNAKE` consts. Conversion names per API Guidelines: `as_` (cheap borrow), `to_` (expensive), `into_` (consuming). Shorts: `tx`/`rx`, `n`, `s`, `v`, `buf`, `f`, `e`/`err`, `'a`, `T`.

```rust
fn load(path: &Path) -> anyhow::Result<Config> {
    let text = fs::read_to_string(path)
        .with_context(|| format!("read {}", path.display()))?;
    let cfg = toml::from_str(&text)?;
    Ok(cfg)
}

*counts.entry(word).or_insert(0) += 1;
let total: u64 = orders.iter().map(|o| o.cents).sum();
let Some(user) = users.get(&id) else { return Err(Error::NotFound(id)) };
```

## Before / After

More in `../examples.md` §6 (unwrap and clone).

### 1. Manual matching and loops (surface)

**Before**
```rust
// Function to get the names of all adult users
fn get_adult_user_names(users: &Vec<User>) -> Vec<String> {
    let mut result_names: Vec<String> = Vec::new();
    for i in 0..users.len() {
        let user = users[i].clone();
        if user.age >= 18 {
            match user.nickname {
                Some(nick) => result_names.push(nick),
                None => result_names.push(user.name),
            }
        }
    }
    return result_names;
}
```

**After**
```rust
fn adult_names(users: &[User]) -> Vec<String> {
    users
        .iter()
        .filter(|u| u.age >= 18)
        .map(|u| u.nickname.clone().unwrap_or_else(|| u.name.clone()))
        .collect()
}
```

- Cut: `&Vec<T>` parameter (`&[T]` accepts more), cloning every whole `User`, index loop, `match` that is `unwrap_or_else`, `return` at the tail.
- Kept: nickname preferred over name, the `Vec<String>` return.

### 2. Stringly errors in a library (logic)

**Before**
```rust
pub fn parse_port(s: &str) -> Result<u16, String> {
    if s.is_empty() {
        return Err("Error: Port string is empty!".to_string());
    }
    match s.parse::<u16>() {
        Ok(port) => {
            if port == 0 {
                Err("Error: Port cannot be zero!".to_string())
            } else {
                Ok(port)
            }
        }
        Err(e) => Err(format!("Error: Failed to parse port: {}", e)),
    }
}
```

**After**
```rust
#[derive(Debug, thiserror::Error)]
pub enum PortError {
    #[error("invalid port {0:?}")]
    Parse(String, #[source] std::num::ParseIntError),
    #[error("port 0 is reserved")]
    Zero,
}

pub fn parse_port(s: &str) -> Result<u16, PortError> {
    match s.parse::<u16>() {
        Ok(0) => Err(PortError::Zero),
        Ok(p) => Ok(p),
        Err(e) => Err(PortError::Parse(s.to_owned(), e)),
    }
}
```

- Cut: `String` errors callers can't match on, a separate empty check (`"".parse()` already fails), "Error:" prefixes and `!`.
- Kept: rejection of empty, non-numeric and zero input. In an application (not a library), `anyhow::bail!` would be simpler.
