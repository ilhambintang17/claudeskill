# Naming

Language-specific naming lives in `lang/*.md`. This file holds the rules that apply everywhere.

## The scope rule

Name length follows how far the name travels. The Go wiki puts it as: prefer `c` to `lineCount` and `i` to `sliceIndex` for short-lived locals; the further a name is from its declaration, the more it needs to say. Most languages' communities work the same way, with different defaults.

| Scope | Typical name |
|---|---|
| A 1-5 line loop or lambda | `i`, `k, v`, `x`, `u`, `e` |
| A local in a short function | `user`, `total`, `resp`, `cfg` |
| A field, parameter of a public function, package-level var | `retryDelay`, `pendingRefunds` |
| An exported type or function | the domain noun or verb: `Invoice`, `ParseDuration` |

Shorter is not always more human. `isUserAuthenticated` is normal in Java, JS and C#. `errorMessage` stays `errorMessage` when it holds a message; `err` is for the error value itself.

## Tells

| Tell | Why | Better |
|---|---|---|
| `userDataObject`, `orderInfoData`, `resultList` | Type or role words that add nothing | `user`, `order`, `results` |
| `processData`, `handleInput`, `manageUsers`, `performCalculation` | Verb with no information | Say what happens: `parseHeader`, `dedupeUsers`, `applyDiscount` |
| `calculateTotalPriceWithTaxAndDiscount` | Name is the docstring | `totalWithTax` plus a clear signature |
| `helper`, `util`, `utils2`, `misc`, `common` modules | Junk drawer | Name by content: `dates`, `money`, `retry` |
| `data`, `info`, `item`, `value`, `obj`, `thing` at wide scope | Says nothing | Name what it is |
| `temp1`, `temp2`, `myVar`, `foo` outside examples | Placeholder left in | Name what it holds |
| `flag`, `status`, `check` as booleans | Doesn't say which state is true | `done`, `found`, `expired`, `hasAccess` |
| Same concept named three ways in one file (`user`, `account`, `member`) | Inconsistent vocabulary; CodeRabbit measured 2x more naming inconsistencies in AI PRs | Pick the codebase's word |
| `IUserService` + `UserServiceImpl` in a codebase that doesn't use them | Imported Java/C# habit | Follow the project |
| `handleClickEvent`, `onClickHandler` | Redundant wrapper words | `onClick` / `handleClick` per framework convention |

## Universal short names

These are standard nearly everywhere and read as experienced, not lazy:

- loop: `i`, `j`, `k`, `n` (count), `idx` only if `i` is taken
- maps: `k`, `v`, `key`, `val`
- errors: `err` (Go, JS, Rust var), `e` / `ex` (Python, Java, C# catch)
- web: `req`, `res`, `resp`, `ctx`, `w`, `r` (Go)
- infra: `db`, `tx`, `conn`, `cfg`, `opts`, `args`, `env`, `log`/`logger`, `mu`, `wg`
- data: `df` (pandas), `arr`, `buf`, `src`, `dst`, `prev`, `next`, `acc`

Don't use a short name that only the author knows (`usrAcctMgr`, `procQ`).
