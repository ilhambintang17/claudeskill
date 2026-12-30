# C / C++

Baseline: the project's clang-format and naming convention (Google, LLVM, Qt, Unreal and Chromium all differ). C++ Core Guidelines for semantics.

## How working C++ developers write it

- RAII for every resource: `std::unique_ptr`, `std::vector`, `std::lock_guard`/`std::scoped_lock`, `std::fstream`. Raw `new`/`delete` is rare in modern code.
- Pass by `const&` for non-trivial inputs, by value for cheap types or when you'd copy anyway; return by value (move/elision handles it).
- `auto` where the type is obvious or unspellable (iterators, lambdas); spelled-out types where they help the reader.
- Range-for and `<algorithm>`/`<ranges>`: `std::ranges::find_if`, `std::erase_if`, `std::accumulate`.
- Early returns. Core Guidelines NR.2 explicitly rejects "single return".
- `enum class`, `constexpr`, `std::optional`, `std::string_view`, `std::span` where the standard version allows.
- Comments state intent (NL.2) and stay crisp (NL.3); NL.1: don't say in comments what can be said in code.
- Error handling per project: exceptions, error codes, `std::expected` (C++23), or `absl::Status`. Don't mix styles in one codebase.

## Quick tells table (syntax and idioms)

| Tell | Fix |
|---|---|
| `NULL` or `0` for pointers in C++ | `nullptr` |
| `new` without owner; manual `delete` in destructor | `std::unique_ptr` / container |
| Getter and setter for every private member of a plain struct | `struct` with public members |
| Abstract interface class with one derived class | Concrete class; template or `std::function` if a seam is needed |
| `try { ... } catch (...) { std::cerr << "An error occurred" << std::endl; }` | Catch specific types or let it propagate |
| `std::endl` on every line | `'\n'` (endl flushes) |
| `using namespace std;` in a header | Never in headers |
| Doxygen block with `@brief`, `@param`, `@return` on a private inline helper | Delete |
| `if (ptr != nullptr) { if (ptr->x != nullptr) { ... } }` | Early return or references for non-null |
| Hand-written loops for find/count/copy | `<algorithm>` |
| `#define` constants | `constexpr` |
| C-style casts | `static_cast` etc. — and question why the cast is needed |

## C specifics

- Check every return value that can fail; `goto cleanup` for single-exit cleanup is idiomatic C, not a smell.
- `size_t` for sizes, `const` on pointer params you don't modify, `static` for file-local functions.
- Short names are traditional: `p`, `n`, `len`, `buf`, `fd`, `fp`, `ret`, `rc`.

## Logic patterns in C / C++

| Pattern | How it shows up | Fix |
|---|---|---|
| Interface for one class | `class IFoo { virtual ... = 0; }` + `FooImpl` | Concrete class; template or `std::function` if a seam is needed |
| Getters/setters for plain data | Private fields with trivial accessors and no invariant | `struct` with public members |
| Catch-all | `catch (...) { std::cerr << "An error occurred"; return {}; }` | Catch specific exceptions where you can recover; let others propagate |
| Mixed error models | Exceptions in one function, `bool` + out-param in the next, `errno` in a third | Use the project's model (exceptions, `std::expected`, `absl::Status`) consistently |
| Manual resource management | `new`/`delete`, `fopen`/`fclose`, `lock()`/`unlock()` on every path | RAII: `unique_ptr`, containers, `std::fstream`, `std::scoped_lock` |
| Shared ownership by default | `std::shared_ptr` everywhere "to be safe" | `unique_ptr` or plain values; `shared_ptr` only for real shared lifetime |
| Defensive null checks on references or `this` | `if (this == nullptr)`, checking a pointer that was just dereferenced | References for non-null; check pointers once at entry |
| Hand-written algorithms | Loops for find, count, sort, unique, accumulate | `<algorithm>`, `<numeric>`, `<ranges>` |
| Premature templates/CRTP | Template parameters and policy classes for one type | Plain function or class |
| Copies in loops | `for (auto x : bigVector)`, passing `std::string` by value then copying | `const auto&`; `std::string_view` for read-only strings |
| Thread-unsafe statics | Function-local caches without locks in code that runs on threads | `std::mutex`, `std::call_once`, or no global state |
| C: unchecked returns | `fwrite`, `fclose`, `malloc`, `snprintf` results ignored | Check them; `goto cleanup` for single-exit cleanup |

## Writing patterns in C / C++

| Pattern | How it shows up | Fix |
|---|---|---|
| Doxygen on everything | `@brief`, `@param`, `@return` on private inline helpers and getters | Keep for public headers; delete on obvious internals |
| Comments that say what code says | `// Constructor`, `// Getter for host`, `// Increment i` | Delete (Core Guidelines NL.1) |
| Banner separators | `// ===================== Helpers =====================` | Delete; split the file if needed |
| Output from library code | `std::cout << "User found successfully!" << std::endl;` | No prints from library functions; return values or log via the project's logger |
| Error strings | `"Error: Failed to open file!"` | `"open " + path.string() + ": " + std::strerror(errno)` |
| `std::endl` | On every line | `'\n'`; flush only when needed |

## Naming

Follow the project: Google (`snake_case` vars, `PascalCase` types and functions, `kConstant`), LLVM (`CamelCase` vars), STL-style (`snake_case` everything). Members: `name_` (Google), `m_name` (Qt/MS), or plain. Shorts: `it`, `n`, `i`, `p`, `os`, `is`, `ss`, `lk` (lock).

```cpp
auto it = std::ranges::find_if(users, [&](const User& u) { return u.id == id; });
if (it == users.end()) return std::nullopt;
return *it;
```

## Before / After

### 1. Ceremony class for a plain record (logic + surface)

**Before**
```cpp
/**
 * @brief Interface for a configuration provider.
 */
class IConfigProvider {
public:
    virtual ~IConfigProvider() = default;
    virtual std::string getHost() const = 0;
    virtual int getPort() const = 0;
};

/**
 * @brief Default implementation of the configuration provider.
 */
class DefaultConfigProviderImpl : public IConfigProvider {
private:
    std::string m_host;
    int m_port;

public:
    // Constructor
    DefaultConfigProviderImpl(std::string host, int port) : m_host(host), m_port(port) {}

    // Getter for host
    std::string getHost() const override { return m_host; }

    // Getter for port
    int getPort() const override { return m_port; }
};

IConfigProvider* createConfigProvider() {
    return new DefaultConfigProviderImpl("localhost", 8080);
}
```

**After**
```cpp
struct Config {
    std::string host = "localhost";
    int port = 8080;
};
```

- Cut: interface with one implementation, getters on data with no invariant, a factory returning an owning raw pointer (a leak for every caller that forgot `delete`), comments naming the constructor and getters.
- Kept: the defaults.
- Keep a class with private members if there's an invariant to protect (port range validated in the constructor, for example).

### 2. Nested checks, catch-all, chatty output (logic + writing)

**Before**
```cpp
// Function to find a user by ID in the list of users
std::optional<User> findUserById(const std::vector<User>& userList, int userId) {
    try {
        // Check if the list is not empty
        if (!userList.empty()) {
            // Iterate through each user in the list
            for (size_t index = 0; index < userList.size(); index++) {
                // Check if the current user's ID matches
                if (userList[index].id == userId) {
                    std::cout << "User found successfully!" << std::endl;
                    return userList[index];
                }
            }
        }
        std::cout << "User not found." << std::endl;
        return std::nullopt;
    } catch (...) {
        std::cerr << "An error occurred while finding user" << std::endl;
        return std::nullopt;
    }
}
```

**After**
```cpp
std::optional<User> findUser(const std::vector<User>& users, int id) {
    auto it = std::ranges::find(users, id, &User::id);
    if (it == users.end()) return std::nullopt;
    return *it;
}
```

- Cut: `try/catch (...)` around code that can't throw anything you'd handle (only `bad_alloc` from the copy), an empty-check the loop already covers, an index loop, prints from a lookup function, narrating comments.
- Kept: the `std::optional` return contract.
- Pre-C++20: `std::find_if(users.begin(), users.end(), [&](const User& u) { return u.id == id; })`.

### 3. Manual resource handling (logic)

**Before**
```cpp
bool writeReport(const char* path, const std::vector<std::string>& lines) {
    FILE* fp = fopen(path, "w");
    if (fp == NULL) {
        printf("Error: Failed to open file!\n");
        return false;
    }
    for (int i = 0; i < (int)lines.size(); i++) {
        if (fprintf(fp, "%s\n", lines[i].c_str()) < 0) {
            printf("Error: Failed to write to file!\n");
            fclose(fp);
            return false;
        }
    }
    fclose(fp);
    printf("Report written successfully!\n");
    return true;
}
```

**After**
```cpp
void writeReport(const std::filesystem::path& path, const std::vector<std::string>& lines) {
    std::ofstream out(path);
    if (!out) throw std::runtime_error("open " + path.string());
    for (const auto& line : lines) out << line << '\n';
    if (!out) throw std::runtime_error("write " + path.string());
}
```

- Cut: manual `fclose` on every path, C casts, `NULL`, success prints.
- Changed: errors are exceptions instead of `false`. Only do this if the codebase uses exceptions; in an `-fno-exceptions` or status-code codebase, keep the `bool` (or return `absl::Status`) and just use RAII for the file.

### 4. C: nested error handling vs `goto` cleanup (logic)

**Before**
```c
int copy_file(const char *src_path, const char *dst_path) {
    FILE *src_file = fopen(src_path, "rb");
    if (src_file != NULL) {
        FILE *dst_file = fopen(dst_path, "wb");
        if (dst_file != NULL) {
            char *buffer = malloc(4096);
            if (buffer != NULL) {
                size_t bytes_read;
                while ((bytes_read = fread(buffer, 1, 4096, src_file)) > 0) {
                    fwrite(buffer, 1, bytes_read, dst_file);
                }
                free(buffer);
                fclose(dst_file);
                fclose(src_file);
                printf("File copied successfully!\n");
                return 0;
            } else {
                printf("Error: Memory allocation failed!\n");
                fclose(dst_file);
                fclose(src_file);
                return -1;
            }
        } else {
            printf("Error: Could not open destination file!\n");
            fclose(src_file);
            return -1;
        }
    } else {
        printf("Error: Could not open source file!\n");
        return -1;
    }
}
```

**After**
```c
int copy_file(const char *src, const char *dst) {
    char buf[4096];
    size_t n;
    int rc = -1;
    FILE *in = NULL, *out = NULL;

    if (!(in = fopen(src, "rb")))
        goto done;
    if (!(out = fopen(dst, "wb")))
        goto done;

    while ((n = fread(buf, 1, sizeof buf, in)) > 0)
        if (fwrite(buf, 1, n, out) != n)
            goto done;
    if (ferror(in))
        goto done;
    rc = 0;

done:
    if (out && fclose(out) != 0)
        rc = -1;
    if (in)
        fclose(in);
    return rc;
}
```

- Cut: three levels of nesting with cleanup repeated on every branch, `malloc` for a fixed small buffer, `printf` to stdout from a library function.
- Fixed: short writes, read errors and a failed `fclose` (where buffered write errors show up) were all ignored and reported as success.
- Kept: the `0` / `-1` contract. Callers can read `errno` for the reason; print in the caller, to stderr.
