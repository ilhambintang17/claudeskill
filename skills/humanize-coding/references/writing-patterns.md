# Writing Patterns

The prose that ships with code: comments, docstrings, log lines, error messages, user-facing strings, commit messages, PR descriptions, and the chat reply around a code block. This is where the humanizer method applies most directly. Stock phrasing, staged openers, and saying the same thing twice show up here exactly as they do in essays.

OX Security rated "Comments Everywhere" as the most frequent AI code anti-pattern (90-100% of the AI repos it studied).

---

## A. Comments

### 1. Narrating comments

A comment that says in English what the next line says in code.

**Before**
```python
# Get the user from the database
user = db.get_user(user_id)
# Check if the user exists
if user is None:
    # Raise an error if not found
    raise NotFound(user_id)
```

**After**
```python
user = db.get_user(user_id)
if user is None:
    raise NotFound(user_id)
```

**Keep** comments that say why: a business rule ("refunds after 30 days go through finance"), a workaround with its cause ("Safari 15 drops the first event"), a units or invariant note, a reference to a spec, RFC or issue. Google's documentation guide puts it plainly: inline comments exist to give information the code can't express, usually the reason. C++ Core Guidelines NL.1/NL.2: don't say in comments what can be said in code; state intent.

### 2. Tutorial structure

`# Step 1: Validate input`, `# Step 2: Process data`, `# --- Helper functions ---`, `# ===== MAIN =====`, `#region` blocks around 20 lines.

**Fix**: delete. If the steps are real, make each a well-named function or let blank lines separate them.

### 3. Agent changelog comments

Comments describing the edit instead of the code: `# Updated to handle None`, `// Fixed: now uses async`, `# New: added retry logic`, `// Changed from X to Y`, `# Refactored for clarity`, `# This is the corrected version`. Strong tell: no human leaves the diff description inside the file. That belongs in the commit message.

**Fix**: delete. If the reason matters to future readers, rewrite as a why comment about the current code.

### 4. Hedging and disclaimer comments

`# In a real application you would...`, `# For simplicity, we...`, `# Note: this is a basic implementation`, `# You may want to add error handling here`, `# Replace with your actual API key`.

**Fix**: delete, and either do the real thing or tell the user in the reply what's missing.

### 5. Docstrings for trivial functions

A ten-line Google-style docstring with `Args:` and `Returns:` on a three-line private function whose name and types already say everything. Google's Python guide exempts functions that are not externally visible, very short, and obvious; Google's Java guide exempts simple, obvious methods like `getFoo()` (section 7.3.1).

**Before**
```python
def _is_expired(token: Token, now: datetime) -> bool:
    """
    Check whether the token is expired.

    Args:
        token (Token): The token to check.
        now (datetime): The current time.

    Returns:
        bool: True if the token is expired, False otherwise.
    """
    return token.expires_at <= now
```

**After**
```python
def _is_expired(token: Token, now: datetime) -> bool:
    return token.expires_at <= now
```

**Keep** docstrings on public API, on anything with non-obvious behavior (side effects, raised exceptions, units, thread safety), and wherever the project requires them. When writing one, say what the signature can't: "Raises KeyError if the tenant was deleted" beats "Returns the tenant."

### 6. Docstrings that restate the name

`"""Initializes the class."""` on `__init__`. `/** Gets the name. @return the name */`. `/// Constructor for Foo`. `@param id the id`.

### 7. Comment on every closing brace, import, or variable

`} // end if`, `} // end for`, `import os  # for file operations`, `count = 0  # counter`.

### 8. TODOs that will never happen

`# TODO: add error handling`, `# TODO: optimize`, `# TODO: add tests` with no owner, issue or condition.

**Fix**: do it now, drop it, or make it specific (`# TODO(#412): drop once all clients send v2 headers`).

### 9. Decorative formatting

Emoji in comments, ASCII boxes, bold markdown in comments (`# **Important:**`), comments in title case.

---

## B. Runtime strings

### 10. Celebratory and emoji logs

`print("✅ Successfully connected to database!")`, `logger.info("🚀 Starting server...")`, `console.log("🎉 Done!")`.

**After**: `log.info("connected to db", host=host)` or nothing at all. Logs are for operators grepping at 3am: lowercase, factual, with the identifying values.

### 11. Generic error messages

`"An error occurred"`, `"Something went wrong"`, `"Error processing request"`, `"Invalid input"`. They tell the reader nothing they can act on.

**After**: say what failed and with what: `f"parse {path}: line {n}: expected ':'"`, `"user 42 has no billing address"`.

### 12. Polite, capitalized, exclamatory error strings

`"Error: Failed to open the file. Please check the path and try again!"`. Go's Code Review Comments: error strings are not capitalized and don't end with punctuation, because they get wrapped into longer messages (`open config: permission denied`). Rust, Python and most CLI conventions follow similar habits.

User-facing messages are different: write them for the user in plain words, without blame, and with a next step. Don't put user-facing prose in internal exceptions.

### 13. Redundant log-then-raise text

`logger.error(f"Failed to load config: {e}"); raise ConfigError(f"Failed to load config: {e}")`. One message, at the right layer.

### 14. Over-structured print output

A CLI tool that prints headers, separators, and summary tables for a one-line result. `print("=" * 50)`.

---

## C. Commit messages and PR descriptions

### 15. Press-release commits

**Before**
```
feat: Enhance user authentication flow with robust error handling

This commit introduces comprehensive improvements to the authentication
module, ensuring a seamless and secure user experience. Key changes include:
- Implemented robust validation
- Enhanced error handling
- Improved code readability and maintainability
```

**After**
```
auth: reject expired refresh tokens instead of reissuing them

Refresh accepted tokens up to 24h past expiry because the check
compared against issued_at. Compare against expires_at.
```

Say what changed and why, in the project's commit style. Drop "comprehensive", "robust", "seamless", "enhance", "improve readability", "ensure". Use the `caveman-commit` skill if the user wants Conventional Commits.

### 16. PR descriptions with empty sections

Headings like "Overview", "Changes", "Benefits", "Testing" filled with restatements of the diff. Keep what a reviewer needs: why, what to look at, how it was tested, risks.

---

## D. The reply around the code

### 17. Chatbot wrappers

"Here's the improved, human-like version of your code:", "This code is clean, efficient, and follows best practices.", "Let me know if you'd like any further modifications!", "I've made the following changes to make it more readable:" followed by a bullet list restating the diff.

**Fix**: give the code. Then a few lines on what changed that the user couldn't see at a glance (behavior, API, risk).

### 18. Self-praise and inflated claims

"production-ready", "robust", "enterprise-grade", "blazingly fast", "follows all best practices". Show the test result instead.

### 19. Re-explaining the basics

Explaining what a list comprehension or `async/await` is to a user who wrote one. Match the user's level from their own code.

---

## E. Word list

Words that rarely appear in human code comments, commit messages or logs, and very often in AI ones. Not banned, just suspicious in bulk:

comprehensive, robust, seamless(ly), leverage, utilize, facilitate, ensure, enhance, streamline, elegant, efficient(ly), crucial, essential, delve, encapsulate, orchestrate, a variety of, in order to, it is important to note, note that, please note, this function is responsible for, this method serves to, helper function to, utility function for, the following code, as mentioned above, successfully.

For Indonesian comments or messages, also check `../../stop-slop/references/bahasa-indonesia.md` and `ai-vocabulary.md`.
