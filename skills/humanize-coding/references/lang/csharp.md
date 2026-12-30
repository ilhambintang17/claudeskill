# C#

Baseline: Microsoft's C# coding conventions and .NET Framework Design Guidelines, the project's `.editorconfig` and analyzers.

## How working C# developers write it

- `var` when the type is obvious from the right side or unimportant (Microsoft's guidance); explicit types when they help.
- `async`/`await` all the way; methods returning `Task` get the `Async` suffix (Task-based Asynchronous Pattern). `ConfigureAwait(false)` in libraries per project policy.
- LINQ for queries over collections; loops when it would hide side effects.
- Nullable reference types enabled; `?.`, `??`, `??=`, `is null`, `is not null`.
- Records for immutable data, `init` setters, pattern matching and switch expressions.
- `using` declarations for disposables.
- Exceptions for exceptional cases; catch specific types; `throw;` to rethrow (not `throw ex;`, which loses the stack).
- XML doc comments on public API in libraries.
- Interfaces are common because DI containers want them; follow the project, but don't add one for an internal helper.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `catch (Exception ex) { Console.WriteLine("An error occurred: " + ex.Message); }` | Specific type, logger, or let it propagate |
| `throw ex;` | `throw;` |
| `/// <summary>Gets or sets the name.</summary>` on every auto-property | Delete unless the project requires it |
| `IUserService` + `UserService` + `UserServiceFactory` + `UserServiceProvider` | Interface (if DI needs it) + class |
| `if (user != null && user.Address != null && user.Address.City != null)` | `user?.Address?.City` |
| `.Result` or `.Wait()` on tasks | `await` |
| `async void` outside event handlers | `async Task` |
| `List<string> names = new List<string>();` | `var names = new List<string>();` or `List<string> names = [];` (C# 12) |
| `#region` around every member group in a small class | Delete |
| `string.Format("{0} {1}", a, b)` | Interpolation `$"{a} {b}"` |

## Logic patterns in C#

| Pattern | How it shows up | Fix |
|---|---|---|
| Catch, log, `throw ex` | Loses the stack trace and logs the same error per layer | `throw;` if rethrowing; usually handle once in middleware |
| Catch-all returning defaults | `catch (Exception) { return null; }` / `return new List<T>()` | Specific exceptions; let the rest propagate |
| Sync-over-async | `.Result`, `.Wait()`, `async void` | `await` all the way; `async Task` |
| Null guards on DI dependencies | `_repo = repo ?? throw new ArgumentNullException(...)` in every service | The container doesn't pass null; keep guards on public library APIs |
| Interface + factory + provider for one class | `IUserService`, `UserServiceFactory`, `UserServiceProvider` | Interface only if DI or tests need it; no factory |
| Repository over EF Core for simple CRUD | `IRepository<T>` wrapping `DbSet<T>` method by method | Use `DbContext` directly unless the project has the pattern |
| N+1 with EF | Lazy-loaded navigation inside a loop | `Include`, projection with `Select` |
| Missing `CancellationToken` flow | Async methods that don't accept or pass tokens in ASP.NET code | Accept and pass `CancellationToken` |
| `IDisposable` leaks | `new HttpClient()` per request; no `using` | `IHttpClientFactory`; `using` declarations |

## Writing patterns in C#

| Pattern | How it shows up | Fix |
|---|---|---|
| XML docs on everything | `/// <summary>Gets or sets the name.</summary>` on auto-properties, "Initializes a new instance of..." | Keep for public library APIs; delete restatements |
| `#region` blocks | Around fields, constructors and methods of a 50-line class | Delete |
| Exception messages | `throw new Exception("An error occurred!")` | Specific type with facts: `new InvalidOperationException($"order {id} already shipped")` |
| Logging | `_logger.LogInformation("Order cancelled successfully!")`; interpolated strings in log calls | Message templates: `_logger.LogInformation("Cancelled order {OrderId}", id)` |

## Naming

`PascalCase` types, methods, properties, public fields; `camelCase` locals and parameters; `_camelCase` private fields; `I` prefix on interfaces (this is the real convention in C#). Shorts: `e` (event args), `ex` (exception), `sb`, `ct` (CancellationToken), `ctx`, `db`.

```csharp
public async Task<Order?> GetOrderAsync(int id, CancellationToken ct)
{
    var order = await _db.Orders.FindAsync([id], ct);
    return order is { IsDeleted: false } ? order : null;
}
```

## Before / After

### 1. Swallowed errors, `throw ex`, doc noise (logic + writing)

**Before**
```csharp
/// <summary>
/// Service for managing orders.
/// </summary>
public class OrderManagementService : IOrderManagementService
{
    private readonly IOrderRepository _orderRepository;
    private readonly ILogger<OrderManagementService> _logger;

    /// <summary>
    /// Initializes a new instance of the <see cref="OrderManagementService"/> class.
    /// </summary>
    public OrderManagementService(IOrderRepository orderRepository, ILogger<OrderManagementService> logger)
    {
        _orderRepository = orderRepository ?? throw new ArgumentNullException(nameof(orderRepository));
        _logger = logger ?? throw new ArgumentNullException(nameof(logger));
    }

    /// <summary>
    /// Cancels the order with the specified ID.
    /// </summary>
    /// <param name="orderId">The order ID.</param>
    /// <returns>True if successful, otherwise false.</returns>
    public async Task<bool> CancelOrderAsync(int orderId)
    {
        try
        {
            var order = await _orderRepository.GetByIdAsync(orderId);
            if (order != null)
            {
                if (order.Status != OrderStatus.Shipped)
                {
                    order.Status = OrderStatus.Cancelled;
                    await _orderRepository.SaveAsync(order);
                    _logger.LogInformation("Order cancelled successfully!");
                    return true;
                }
                else
                {
                    return false;
                }
            }
            return false;
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "An error occurred while cancelling the order");
            throw ex;
        }
    }
}
```

**After**
```csharp
public class OrderService(IOrderRepository orders, ILogger<OrderService> log) : IOrderService
{
    public async Task<bool> CancelAsync(int orderId, CancellationToken ct = default)
    {
        var order = await orders.GetByIdAsync(orderId, ct);
        if (order is null || order.Status == OrderStatus.Shipped)
            return false;

        order.Status = OrderStatus.Cancelled;
        await orders.SaveAsync(order, ct);
        log.LogInformation("Cancelled order {OrderId}", orderId);
        return true;
    }
}
```

- Cut: XML docs that restate names, null guards on DI-injected dependencies (the container never passes null), nested ifs, catch-log-`throw ex` (which also destroyed the stack trace), "successfully!".
- Kept: the interface (the DI registration uses it), the `bool` contract, a structured log with the id.
- Primary constructors need C# 12; on older versions keep the constructor and fields, without the null checks. If `IOrderRepository` methods take no `CancellationToken`, don't add one.

### 2. Manual LINQ (surface)

**Before**
```csharp
List<string> activeUserEmails = new List<string>();
foreach (User user in users)
{
    if (user.IsActive == true)
    {
        if (!string.IsNullOrEmpty(user.Email))
        {
            activeUserEmails.Add(user.Email.ToLower());
        }
    }
}
```

**After**
```csharp
var emails = users
    .Where(u => u.IsActive && !string.IsNullOrEmpty(u.Email))
    .Select(u => u.Email.ToLowerInvariant())
    .ToList();
```
`ToLowerInvariant` because email normalization shouldn't depend on the server's culture; that is a small behavior change worth mentioning.
