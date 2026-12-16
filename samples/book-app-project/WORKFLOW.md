# Search by Year Workflow Record

## Context

The course assignment was to add a CLI command that finds books published
between two years, starting with `@samples/book-app-project/books.py`.

## Plan

1. Add an inclusive `find_by_year_range()` collection method with year validation.
2. Add a CLI handler and expose it as `python book_app.py search`.
3. Add type hints, tests, and clear error messages.
4. Review the model, CLI, and tests for bugs and maintainability.
5. Document usage and run the Python sample tests.

## Implementation

- Added year-range search, rejecting nonnumeric input, reversed ranges, and
  years outside `1` through the current year.
- Added type hints to CLI functions and tests.
- Validated book title, author, and year values; normalized surrounding
  whitespace in titles and author searches.
- Made the default JSON path independent of the working directory and reject
  malformed or invalidly structured data with a warning.
- Updated the README with command prompts, inclusive range behavior, and the
  fact that invalid input does not change the collection or saved data.

## Review

The review identified invalid book additions, malformed JSON records,
whitespace-sensitive author searches, and a working-directory-dependent data
path. These issues were addressed and regression tests were added.

## Tests

Command:

```bash
python -m pytest samples/book-app-project/tests/
```

Result: **35 passed**.

## Suggested Commit Message

```text
feat(book-app): add validated year-range search
```

This message is a suggestion only; the changes have not been committed.
