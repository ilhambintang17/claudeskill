# JavaScript / TypeScript

Baseline: the project's ESLint/Prettier/Biome config and `tsconfig`. Semicolons, quotes and import style come from the project, not from this file.

## How working JS/TS developers write it

- `const` by default, `let` when reassigned, never `var` in new code.
- Destructuring for props and options: `function Row({ user, onSelect })`.
- `?.` and `??` instead of `a && a.b && a.b.c` and `x !== null && x !== undefined ? x : d`. Note `??` vs `||`: `||` also replaces `0` and `""`.
- `map`/`filter`/`find`/`some`/`every`/`flatMap`; a `for...of` loop when there's `await` or early exit.
- `async/await`; `.then` chains only for short one-off transforms. `Promise.all` for independent work.
- Template literals, object shorthand, spread for shallow copies.
- Errors: `throw new Error("...")` or a project error class; `catch (err)`; no catch that just logs.
- TypeScript: let inference work for locals and return types of private functions; annotate exported functions and public module boundaries when the project wants it (typescript-eslint's `explicit-function-return-type` is opt-in for a reason).
- `unknown` for data you haven't validated, then narrow (zod, type guards). `any` only with a reason.
- Union types and discriminated unions instead of class hierarchies and enums of strings.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `try { ... } catch (error) { console.error("Error:", error) }` then continue | Let it throw, or handle a specific case |
| `if (!response.ok) throw new Error(\`HTTP error! status: ${response.status}\`)` copied verbatim into every fetch | One small fetch wrapper the codebase already has, or a specific message |
| Promise call without `await` or `.catch` | Await it or handle rejection |
| `as SomeType` / `as unknown as T` to silence the compiler | Fix the type or add a guard |
| `interface IUser` in a codebase without the prefix | `User` |
| `type UserType = {...}` | `type User = {...}` |
| `export default class UserService { static getUser() {} }` | Plain exported functions |
| JSDoc `@param {string} id - The id` in a `.ts` file | Types are already there; delete |
| `useEffect` with subscription, no cleanup return | Return the unsubscribe |
| `key={index}` on a reorderable list | Stable id |
| `useCallback`/`useMemo` around everything | Only where identity or cost matters |
| Missing loading/error/empty states in UI | Handle all three |
| `const handleClickEvent = () => {}` | `handleClick` or `onClick` per project |
| `console.log("🚀 Server started on port " + PORT)` | `log.info({ port }, "listening")` or the framework's log |

## Logic patterns in JS/TS

| Pattern | How it shows up in JS/TS | Fix |
|---|---|---|
| Fake error handling | `try { await x() } catch (e) { console.error(e) }` then `return { success: true }` | Let it reject; handle at the route/error boundary |
| Fallback hides failure | `catch { return [] }`, `data?.items ?? []` on a response that must contain `items` | Throw or return a typed failure; `??` only where absence is valid |
| Unawaited promises | `save(x)` with no `await` / `.catch`; `array.forEach(async ...)` (never awaited) | `await`; `for...of` with `await` or `Promise.all(arr.map(...))` |
| Guards that can't fail | `if (typeof id !== 'string')` when TS already types it; `if (user && user.id)` after a non-null fetch | Trust the types inside; validate with zod (or the project's validator) at the edge |
| Type escape hatches | `as any`, `as unknown as T`, `// @ts-ignore` to silence errors | Fix the type, add a type guard |
| Premature layers | `UserService` class with static methods wrapping one `fetch`; `apiClient.ts` + `userApi.ts` + `useUserApi.ts` for one endpoint | One function; follow the project's data layer if it has one |
| Reinvented utilities | Hand-written `debounce`, `deepClone`, `groupBy`, date math | `structuredClone`, `Object.groupBy`, the project's lodash/date-fns |
| React: effect for derived state | `useEffect(() => setFullName(first + ' ' + last), [first, last])` | Compute during render: `const fullName = ...` |
| React: memo everywhere | `useMemo`/`useCallback` on every value and handler | Only where identity matters (deps, memoized children) or cost is real |
| React: missing states | Only the success render; no loading, error or empty | Handle all three |
| React: no cleanup | Subscriptions, intervals, fetches without abort | Return a cleanup |
| N+1 requests | `await Promise.all(ids.map(id => fetch('/user/' + id)))` when a batch endpoint exists | Batch endpoint or one query |
| Security gaps | No ownership check in an Express handler; `dangerouslySetInnerHTML` with user data; string-built SQL | Check at the boundary; parameterized queries |

## Writing patterns in JS/TS

| Pattern | How it shows up | Fix |
|---|---|---|
| JSDoc duplicating TS types | `@param {string} id - The user ID` above `(id: string)` | Delete; keep JSDoc for behavior and public package APIs |
| Component comment headers | `// UserList component that displays a list of users` | Delete; the name says it |
| Section comments in JSX | `{/* Render the header */}` | Delete |
| Error messages | `throw new Error('Something went wrong!')`, `` `HTTP error! status: ${status}` `` | `` `GET /api/users/${id}: ${res.status}` `` |
| Logs | `console.log('🚀 Server is running on port ' + PORT)`; `console.log` left in components | Project logger (`pino`, framework logger) with fields; remove debug logs |
| User-facing copy | `"Oops! Something went wrong. Please try again later!"` everywhere | Say what failed and what to do; follow the product's tone |
| Type names | `interface IUserProps`, `type UserDataType` | `UserProps`, `User` unless the project uses prefixes |

## Naming

`camelCase` variables and functions, `PascalCase` types/components/classes, `UPPER_SNAKE` for true constants. Shorts: `el`, `btn`, `evt`/`e`, `cb`, `fn`, `res`, `req`, `ctx`, `opts`, `acc`, `prev`. React: `[value, setValue]`, `ref`, `onX` for props, `handleX` for handlers.

## Idioms

```ts
const { data: users = [] } = await api.get<User[]>("/users")
const byId = new Map(users.map(u => [u.id, u]))
const active = users.filter(u => u.active)

const port = Number(process.env.PORT ?? 3000)
const city = order.customer?.address?.city

const [profile, orders] = await Promise.all([getProfile(id), getOrders(id)])

type Result = { ok: true; value: Invoice } | { ok: false; reason: "missing" | "locked" }
```

## Before / After

More in `../examples.md` §3 (fetch with fake error handling).

### 1. React: effect without cleanup, index keys, missing states (logic)

**Before**
```tsx
// UserList component that displays a list of users
const UserList: React.FC = () => {
  // State to store the users
  const [usersData, setUsersData] = useState<any[]>([]);

  // Fetch users when component mounts
  useEffect(() => {
    const fetchUsersData = async () => {
      try {
        const response = await fetch('/api/users');
        const data = await response.json();
        setUsersData(data);
      } catch (error) {
        console.log('Error fetching users:', error);
      }
    };
    fetchUsersData();
  }, []);

  // Render the list of users
  return (
    <ul>
      {usersData.map((user, index) => (
        <li key={index}>{user.name}</li>
      ))}
    </ul>
  );
};
```

**After**
```tsx
function UserList() {
  const [users, setUsers] = useState<User[] | null>(null)
  const [error, setError] = useState<Error | null>(null)

  useEffect(() => {
    const ctrl = new AbortController()
    fetch('/api/users', { signal: ctrl.signal })
      .then(res => {
        if (!res.ok) throw new Error(`GET /api/users: ${res.status}`)
        return res.json()
      })
      .then(setUsers)
      .catch(err => {
        if (err.name !== 'AbortError') setError(err)
      })
    return () => ctrl.abort()
  }, [])

  if (error) return <p>Couldn't load users.</p>
  if (!users) return <p>Loading…</p>
  if (users.length === 0) return <p>No users yet.</p>
  return (
    <ul>
      {users.map(u => <li key={u.id}>{u.name}</li>)}
    </ul>
  )
}
```

- Cut: `any[]`, narrating comments, the catch that only logged (the user saw an empty list forever), `key={index}`.
- Added: loading, error and empty states, and abort on unmount so a late response can't set state on an unmounted component.
- If the project uses React Query/SWR, use that instead of a hand-written effect; that is what the codebase's other components will do.

### 2. Node/JavaScript: callback pyramid and silent promise (logic + surface)

**Before**
```js
// Function to process the uploaded file
function processUploadedFile(filePath, callback) {
  fs.readFile(filePath, 'utf8', function (err, fileContent) {
    if (err) {
      console.log('Error reading file:', err);
      callback(null);
      return;
    }
    var lines = fileContent.split('\n');
    var validLines = [];
    for (var i = 0; i < lines.length; i++) {
      if (lines[i].trim() !== '') {
        validLines.push(lines[i].trim());
      }
    }
    saveToDatabase(validLines); // returns a promise
    callback(validLines);
  });
}
```

**After**
```js
async function importLines(path) {
  const text = await fs.promises.readFile(path, 'utf8')
  const lines = text.split('\n').map(l => l.trim()).filter(Boolean)
  await saveToDatabase(lines)
  return lines
}
```

- Cut: `var`, callback style, an error turned into `callback(null)`, a manual filter loop.
- Fixed: `saveToDatabase` was never awaited, so a failed save was an unhandled rejection and the caller was told it succeeded.
- Changed: the API (promise instead of callback); every caller must be updated, or keep a callback wrapper with `util.callbackify`.
