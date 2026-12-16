# Book Collection App

*(This README is intentionally rough so you can improve it with GitHub Copilot CLI)*

A Python app for managing books you have or want to read.
It can add, remove, and list books. Also mark them as read.

---

## Current Features

* Reads books from a JSON file (our database)
* Searches for books published within an inclusive year range
* Input checking is weak in some areas
* Some tests exist but probably not enough

---

## Files

* `book_app.py` - Main CLI entry point
* `books.py` - BookCollection class with data logic
* `utils.py` - Helper functions for UI and input
* `data.json` - Sample book data
* `tests/test_books.py` - Starter pytest tests
* `WORKFLOW.md` - Context, plan, implementation, review, tests, and commit message

---

## Running the App

```bash
python book_app.py list
python book_app.py add
python book_app.py find
python book_app.py search
python book_app.py remove
python book_app.py help
```

### Search by Publication Year

Run the `search` command and enter the starting and ending years:

```bash
python book_app.py search
```

Example input:

```text
Start year: 1949
End year: 1965
```

The app returns books published in the inclusive range from 1949 through 1965.
Both years must be numbers between 1 and the current year, and the start year
cannot be later than the end year. If either entry is invalid, the app displays
an error and does not change the collection or its saved data.

## Running Tests

```bash
python -m pytest tests/
```

---

## Notes

* Not production-ready (obviously)
* Some code could be improved
* Could add more commands later
