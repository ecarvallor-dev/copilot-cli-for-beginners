import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

import books
import book_app
from books import BookCollection


@pytest.fixture
def collection(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> BookCollection:
    """Create a collection backed by a temporary data file."""
    data_file = tmp_path / "data.json"
    data_file.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(books, "DATA_FILE", str(data_file))
    return BookCollection()


def test_handle_search_year_displays_books_in_year_range(
    collection: BookCollection,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    collection.add_book("1984", "George Orwell", 1949)
    collection.add_book("Dune", "Frank Herbert", 1965)
    monkeypatch.setattr(book_app, "collection", collection)
    answers = iter(["1949", "1965"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    book_app.handle_search_year()

    output = capsys.readouterr().out
    assert "1984 by George Orwell (1949)" in output
    assert "Dune by Frank Herbert (1965)" in output
    assert "The Hobbit" not in output


@pytest.mark.parametrize(
    ("start_year", "end_year"),
    [
        pytest.param("not-a-year", "1965", id="nonnumeric-start-year"),
        pytest.param("1949", "not-a-year", id="nonnumeric-end-year"),
    ],
)
def test_handle_search_year_reports_nonnumeric_input(
    collection: BookCollection,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    start_year: str,
    end_year: str,
) -> None:
    monkeypatch.setattr(book_app, "collection", collection)
    answers = iter([start_year, end_year])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    book_app.handle_search_year()

    assert "Error:" in capsys.readouterr().out
    assert collection.list_books() == []
