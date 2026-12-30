# Go

Baseline: gofmt (non-negotiable), Effective Go, Go Code Review Comments, Google's Go style guide, `go vet` / staticcheck / golangci-lint.

## How working Go developers write it

- Short names for short scopes (the wiki: prefer `c` to `lineCount`, `i` to `sliceIndex`). Receivers are one or two letters of the type, consistent across methods: `func (s *Server)`.
- Error flow indented, happy path at the left margin: `if err != nil { return ..., err }` right after the call.
- Wrap with context using `%w`: `fmt.Errorf("load config %s: %w", path, err)`. Error strings lowercase, no trailing punctuation.
- Handle the error, return it, or (rarely) panic. Don't discard with `_` and don't log-and-return.
- `defer` for cleanup immediately after acquiring.
- Accept interfaces, return structs. Define interfaces at the consumer, small (`io.Reader` sized), and only when there are two implementations or a test needs one.
- Table-driven tests with `t.Run`.
- `context.Context` as the first parameter named `ctx`; don't store it in structs.
- Zero values that work; constructors only when needed.
- No getters named `GetX` — just `X()`; setters `SetX`.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `interface UserRepository` with one implementation, defined next to it | Concrete type; consumer-side interface if a test needs it |
| `errors.New("Failed to connect to database.")` | `errors.New("connect db")` or wrap: `fmt.Errorf("connect %s: %w", dsn, err)` |
| `log.Printf("error: %v", err); return err` | Return wrapped; log once at the top |
| `if err != nil { panic(err) }` in library code | Return the error |
| `GetName()` getter | `Name()` |
| `utils`, `helpers`, `common` packages | Name packages by what they provide |
| `userData := UserData{}` then field-by-field assignment | Composite literal |
| `else` after `return` | Drop the else |
| `interface{}` / `any` where the type is known | Concrete type or generics |
| Goroutine with no way to stop or wait | `errgroup`, `WaitGroup`, context cancellation |
| Java-style `NewUserServiceFactory()` | `NewService()` |
| Doc comment not starting with the name | `// Parse parses ...` per convention |

## Logic patterns in Go

| Pattern | How it shows up | Fix |
|---|---|---|
| Producer-side interfaces | `type UserRepository interface` declared next to its only implementation | Concrete type; small interface at the consumer if a test needs it ("accept interfaces, return structs") |
| Log and return | `log.Printf("failed: %v", err); return err` | Return wrapped with `%w`; log once where it's handled |
| Lost error cause | `return errors.New("failed to get user")` instead of wrapping | `fmt.Errorf("get user %d: %w", id, err)` |
| Errors ignored | `_ = f.Close()` on a file you wrote; `json.Unmarshal(b, &v)` with no check | Check; for writes, the `Close` error matters |
| `panic` for normal errors | `if err != nil { panic(err) }` in a library or handler | Return the error; panic only for programmer bugs |
| `nil, nil` for not found | Callers can't tell missing from success | Sentinel error (`ErrNotFound`) checked with `errors.Is` |
| Goroutine leaks | `go worker()` with no cancellation or wait | `context`, `errgroup`, `sync.WaitGroup` |
| Mutex around everything | `sync.Mutex` on structs never shared between goroutines | Remove; document the concurrency contract |
| Java patterns | Getters `GetName()`, factories, `Manager` structs, inheritance via embedding chains | Exported fields or `Name()`; plain constructors `NewX` only when needed |
| `interface{}`/`any` to be generic | Maps of `any` for known shapes | Struct types; generics where they remove real duplication |
| Over-validated internals | Nil checks on every pointer argument from the same package | Validate at API boundary |

## Writing patterns in Go

| Pattern | How it shows up | Fix |
|---|---|---|
| Doc comments not starting with the name | `// This function retrieves the user` | `// User returns the user with the given id.` (godoc convention) |
| Doc on unexported trivial helpers | Full paragraphs on `func max(a, b int) int` | Delete |
| Error strings | `errors.New("Failed to connect to database.")` | Lowercase, no trailing punctuation: `errors.New("connect db")` (Code Review Comments) |
| Wrap messages that repeat "failed to" | `"failed to open: failed to read: failed to parse"` | Name the operation: `"open config: read: parse: ..."` |
| Logs | `log.Println("✅ Server started successfully!")` | `slog.Info("listening", "addr", addr)` |
| Package names | `utils`, `helpers`, `common`, `models` | Name by what it provides |

## Naming

`MixedCaps`, never underscores. Initialisms keep case: `userID`, `HTTPClient`, `ServeHTTP`. Package names short, lowercase, no stutter (`bytes.Buffer`, not `bytes.BytesBuffer`). Shorts: `ctx`, `err`, `r`, `w`, `db`, `tx`, `mu`, `wg`, `buf`, `n`, `ok`, `t` (tests), `b` (benchmarks), `ch`/`done`.

```go
f, err := os.Open(path)
if err != nil {
	return nil, fmt.Errorf("open %s: %w", path, err)
}
defer f.Close()

var cfg Config
if err := json.NewDecoder(f).Decode(&cfg); err != nil {
	return nil, fmt.Errorf("decode %s: %w", path, err)
}
return &cfg, nil
```

## Before / After

More in `../examples.md` §5 (nested HTTP handler).

### 1. Interface for one type, log-and-return, panics (logic + writing)

**Before**
```go
// UserRepositoryInterface defines the interface for user repository operations.
type UserRepositoryInterface interface {
	GetUserByID(id int) (*User, error)
}

// UserRepositoryImpl is the implementation of UserRepositoryInterface.
type UserRepositoryImpl struct {
	db *sql.DB
}

// NewUserRepositoryImpl creates a new instance of UserRepositoryImpl.
func NewUserRepositoryImpl(db *sql.DB) UserRepositoryInterface {
	if db == nil {
		panic("Database connection cannot be nil!")
	}
	return &UserRepositoryImpl{db: db}
}

// GetUserByID retrieves a user by their ID from the database.
func (repo *UserRepositoryImpl) GetUserByID(id int) (*User, error) {
	var user User
	err := repo.db.QueryRow("SELECT id, name FROM users WHERE id = $1", id).Scan(&user.ID, &user.Name)
	if err != nil {
		log.Printf("Error: Failed to get user by ID %d: %v", id, err)
		return nil, errors.New("Failed to get user.")
	}
	return &user, nil
}
```

**After**
```go
type UserStore struct {
	db *sql.DB
}

func (s *UserStore) User(ctx context.Context, id int) (*User, error) {
	var u User
	err := s.db.QueryRowContext(ctx, "SELECT id, name FROM users WHERE id = $1", id).Scan(&u.ID, &u.Name)
	if errors.Is(err, sql.ErrNoRows) {
		return nil, ErrNotFound
	}
	if err != nil {
		return nil, fmt.Errorf("query user %d: %w", id, err)
	}
	return &u, nil
}
```

- Cut: producer-side interface with one implementation (define a small one at the consumer if a test needs it), constructor that only panics on nil, log-then-return, a new error that threw away the cause, capitalized error string with a period.
- Added: `ctx` and a distinct not-found error, so the handler can return 404 instead of 500.
- Changed: method name and signature; callers must be updated.
