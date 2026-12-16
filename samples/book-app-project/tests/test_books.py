import sys
import os
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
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


def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False


def test_find_by_year_range_returns_inclusive_matches():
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

    with pytest.raises(ValueError, match="positive integers"):
        collection.find_by_year_range(start_year, end_year)


def test_find_by_year_range_rejects_reversed_range():
    collection = BookCollection()

    with pytest.raises(ValueError, match="Start year"):
        collection.find_by_year_range(2000, 1990)


def test_find_by_year_range_returns_empty_list_for_no_matches():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    books = collection.find_by_year_range(2000, 2020)

    assert books == []
