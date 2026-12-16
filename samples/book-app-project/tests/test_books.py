import os
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection

DEFAULT_DATA_FILE = Path(books.DATA_FILE)


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book() -> None:
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False


@pytest.mark.parametrize(
    ("title", "author", "year", "error"),
    [
        pytest.param("", "George Orwell", 1949, "title", id="empty-title"),
        pytest.param("  ", "George Orwell", 1949, "title", id="whitespace-title"),
        pytest.param("1984", "", 1949, "author", id="empty-author"),
        pytest.param("1984", "  ", 1949, "author", id="whitespace-author"),
        pytest.param("1984", "George Orwell", 0, "Year", id="year-zero"),
        pytest.param(
            "1984",
            "George Orwell",
            datetime.now().year + 1,
            "Year",
            id="future-year",
        ),
    ],
)
def test_add_book_rejects_invalid_values(
    title: str,
    author: str,
    year: int,
    error: str,
) -> None:
    collection = BookCollection()

    with pytest.raises(ValueError, match=error):
        collection.add_book(title, author, year)

    assert collection.list_books() == []


def test_add_book_strips_title_and_author() -> None:
    collection = BookCollection()

    book = collection.add_book("  Dune  ", " Frank Herbert ", 1965)

    assert book.title == "Dune"
    assert book.author == "Frank Herbert"


@pytest.mark.parametrize(
    ("search_title", "expected_title"),
    [
        pytest.param("dUnE", "Dune", id="case-insensitive"),
        pytest.param("  Dune  ", "Dune", id="surrounding-whitespace"),
        pytest.param("Missing Book", None, id="not-found"),
    ],
)
def test_find_book_by_title_normalizes_search_title(
    search_title: str,
    expected_title: str | None,
) -> None:
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    book = collection.find_book_by_title(search_title)

    if expected_title is None:
        assert book is None
    else:
        assert book is not None
        assert book.title == expected_title


def test_mark_book_as_read() -> None:
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True


def test_mark_book_as_read_invalid() -> None:
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False


def test_remove_book() -> None:
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None


def test_remove_book_invalid() -> None:
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False


def test_find_by_year_range_returns_inclusive_matches() -> None:
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    collection.add_book("1984", "George Orwell", 1949)
    collection.add_book("Dune", "Frank Herbert", 1965)

    books = collection.find_by_year_range(1949, 1965)

    assert [book.title for book in books] == ["1984", "Dune"]


@pytest.mark.parametrize(
    ("start_year", "end_year"),
    [
        pytest.param(0, 2024, id="start-year-zero"),
        pytest.param(1900, -1, id="end-year-negative"),
    ],
)
def test_find_by_year_range_rejects_non_positive_years(
    start_year: int,
    end_year: int,
) -> None:
    collection = BookCollection()
    current_year = datetime.now().year

    with pytest.raises(
        ValueError,
        match=f"Years must be between 1 and {current_year}, inclusive",
    ):
        collection.find_by_year_range(start_year, end_year)


def test_find_by_year_range_rejects_reversed_range() -> None:
    collection = BookCollection()

    with pytest.raises(ValueError, match="Start year"):
        collection.find_by_year_range(2000, 1990)


@pytest.mark.parametrize(
    ("start_year", "end_year"),
    [
        pytest.param(2020, datetime.now().year + 1, id="end-year-in-future"),
        pytest.param(
            datetime.now().year + 1,
            datetime.now().year + 2,
            id="both-years-in-future",
        ),
    ],
)
def test_find_by_year_range_rejects_future_years(
    start_year: int,
    end_year: int,
) -> None:
    collection = BookCollection()
    current_year = datetime.now().year

    with pytest.raises(
        ValueError,
        match=f"Years must be between 1 and {current_year}, inclusive",
    ):
        collection.find_by_year_range(start_year, end_year)


def test_find_by_year_range_returns_empty_list_for_no_matches() -> None:
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    books = collection.find_by_year_range(2000, 2020)

    assert books == []


def test_find_by_author_ignores_surrounding_whitespace() -> None:
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    matches = collection.find_by_author("  Frank Herbert  ")

    assert [book.title for book in matches] == ["Dune"]


@pytest.mark.parametrize(
    "invalid_data",
    [
        pytest.param("{ invalid json", id="invalid-json"),
        pytest.param('{"books": []}', id="non-list-data"),
        pytest.param('[{"title": "Missing fields"}]', id="missing-fields"),
        pytest.param(
            '[{"title": "Bad year", "author": "A", "year": "1990"}]',
            id="wrong-field-type",
        ),
        pytest.param(
            '[{"title": "Extra field", "author": "A", "year": 1990, "extra": true}]',
            id="unknown-field",
        ),
    ],
)
def test_load_books_rejects_malformed_data(
    invalid_data: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    data_file = Path(books.DATA_FILE)
    data_file.write_text(invalid_data, encoding="utf-8")

    collection = BookCollection()

    assert collection.list_books() == []
    assert "Warning: data.json is invalid." in capsys.readouterr().out


def test_data_file_path_is_anchored_to_module() -> None:
    expected_path = Path(books.__file__).resolve().with_name("data.json")
    assert DEFAULT_DATA_FILE == expected_path
