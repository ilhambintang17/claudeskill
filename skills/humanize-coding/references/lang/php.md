# PHP

Baseline: PSR-1, PSR-12 (now extended and replaced by PER Coding Style), PHP-CS-Fixer/PHP_CodeSniffer config, PHPStan/Psalm level. Framework conventions (Laravel, Symfony, WordPress) override generic rules; WordPress in particular has its own style.

## How working PHP developers write it

- `declare(strict_types=1);` at the top of new files when the project uses it.
- Typed properties, parameter and return types, union and nullable types, `readonly` properties, enums, constructor property promotion (PHP 8+).
- `match` instead of `switch` for value mapping; `?->` and `??` for nullables; named arguments where they clarify.
- Framework helpers over hand-rolled code: Laravel collections, Eloquent scopes, Symfony validators.
- Exceptions with specific classes; let the framework's handler render them.
- Composer autoloading, one class per file, namespaces matching paths (PSR-4).

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `try { ... } catch (Exception $e) { echo "An error occurred: " . $e->getMessage(); }` | Specific exception, or let the framework handle it |
| PHPDoc `@param string $name The name` duplicating native types | Delete; keep PHPDoc only for generics (`array<int, User>`) or extra info |
| `if (isset($arr['k']) && $arr['k'] !== null && $arr['k'] !== '')` | `$arr['k'] ?? null`, then one check |
| Manual getters/setters for every property | Promoted `readonly` constructor properties |
| `UserRepositoryInterface` with one implementation in a small app | Concrete class unless the framework binds interfaces |
| `array()` syntax | `[]` |
| String concatenation for SQL | Prepared statements / query builder |
| Raw `$_POST` used directly | Request object + validation |
| `switch` returning values | `match` |
| `die("Error!")` | Throw |

## Logic patterns in PHP

| Pattern | How it shows up | Fix |
|---|---|---|
| Catch-all in controllers | `catch (\Exception $e) { return response()->json(['error' => $e->getMessage()], 500); }` (also leaks internals) | Let the framework's exception handler render errors |
| Hand validation | `if (empty($request->input('title')))` ladders | Framework validation (`$request->validate`, Symfony Validator, FormRequest) |
| `isset` ladders | `isset($a['b']) && $a['b'] !== null && $a['b'] !== ''` | `$a['b'] ?? null`, then one check; typed DTOs for known shapes |
| Repository/service layers over Eloquent for simple CRUD | `UserRepositoryInterface` + `UserRepository` + `UserService` that forward to `User::find` | Use the model directly unless the project has the layers |
| Success envelopes | `['success' => true, 'message' => '...', 'data' => ...]` on every response | Return the resource and status code, or follow the API's existing envelope |
| N+1 queries | `foreach ($posts as $p) { $p->author->name }` | `Post::with('author')` |
| Unsafe SQL | String-concatenated queries, `$_GET` used directly | Query builder / prepared statements; request objects |
| Silent failures | `@file_get_contents(...)`; `return false` on error | Throw; check return values of functions that return `false` |

## Writing patterns in PHP

| Pattern | How it shows up | Fix |
|---|---|---|
| PHPDoc duplicating native types | `@param string $name The name` over `string $name` | Delete; keep PHPDoc for generics (`array<int, User>`) and extra facts |
| Class header docblocks | `/** Class UserController. Handles user operations. */` | Delete |
| Messages | `'User created successfully!'`, `'An error occurred'` | Let status codes speak; specific messages where needed |
| Logs | `error_log("Error!!!")`, `Log::info('✅ Done')` | `Log::warning('payment declined', ['order' => $id])` |

## Naming

PSR-1: `StudlyCaps` classes, `camelCase` methods, `UPPER_CASE` class constants. Variables: `$camelCase` in most frameworks, `$snake_case` in WordPress and some legacy code — follow the project. Shorts: `$e`, `$i`, `$id`, `$req`/`$request`, `$db`, `$qb`, `$em` (Doctrine).

```php
final class Invoice
{
    public function __construct(
        public readonly int $id,
        public readonly Money $total,
        public readonly ?DateTimeImmutable $paidAt = null,
    ) {}

    public function status(): string
    {
        return match (true) {
            $this->paidAt !== null => 'paid',
            $this->total->isZero() => 'void',
            default => 'open',
        };
    }
}
```

## Before / After

### 1. Getter/setter class and isset chains (surface + logic)

**Before**
```php
<?php

/**
 * Class UserProfile
 * Represents a user profile.
 */
class UserProfile
{
    /** @var string The user's name */
    private $name;

    /** @var string|null The user's email */
    private $email;

    /**
     * Constructor.
     * @param string $name The name
     * @param string|null $email The email
     */
    public function __construct($name, $email = null)
    {
        $this->name = $name;
        $this->email = $email;
    }

    /** Get the name. */
    public function getName() { return $this->name; }

    /** Get the email. */
    public function getEmail() { return $this->email; }
}

function getUserDisplayName($data)
{
    if (isset($data['user']) && $data['user'] !== null) {
        if (isset($data['user']['name']) && $data['user']['name'] !== '') {
            return $data['user']['name'];
        } else {
            return 'Guest';
        }
    } else {
        return 'Guest';
    }
}
```

**After**
```php
<?php

declare(strict_types=1);

final class UserProfile
{
    public function __construct(
        public readonly string $name,
        public readonly ?string $email = null,
    ) {}
}

function displayName(array $data): string
{
    return ($data['user']['name'] ?? '') ?: 'Guest';
}
```

- Cut: PHPDoc that repeated what native types now say, getters for read-only data, nested `isset` chains.
- Kept: `'Guest'` for missing or empty names, nullable email.
- Callers using `getName()` must switch to `->name`; if the class is public API, keep the getters and only add types. Add `strict_types` only if the project uses it.

### 2. Error handling in a controller (logic + writing)

**Before**
```php
public function store(Request $request)
{
    try {
        $title = $request->input('title');
        if (empty($title)) {
            return response()->json(['error' => 'Title is required!'], 400);
        }
        $post = new Post();
        $post->title = $title;
        $post->body = $request->input('body');
        $post->save();
        return response()->json(['success' => true, 'message' => 'Post created successfully!', 'data' => $post]);
    } catch (\Exception $e) {
        return response()->json(['error' => 'An error occurred: ' . $e->getMessage()], 500);
    }
}
```

**After** (Laravel)
```php
public function store(Request $request)
{
    $data = $request->validate([
        'title' => 'required|string|max:200',
        'body' => 'nullable|string',
    ]);

    return response()->json(Post::create($data), 201);
}
```

- Cut: hand validation, catch-all that leaked exception messages to clients, `success`/`message` wrapper.
- Changed: response shape (bare post, 201, Laravel's 422 validation format). Only do this if no client depends on the old shape; otherwise keep the envelope and just drop the catch-all.
- Requires `title`/`body` in `Post::$fillable`.
