import json
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional

DATA_FILE = Path(__file__).resolve().with_name("data.json")


@dataclass
class Book:
    title: str
    author: str
    year: int
    read: bool = False


class BookCollection:
    def __init__(self) -> None:
        self.books: List[Book] = []
        self.load_books()

    def load_books(self) -> None:
        """Load books from the JSON file if it exists."""
        try:
            with Path(DATA_FILE).open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Book data must be a list.")

            loaded_books = []
            for item in data:
                if not isinstance(item, dict):
                    raise ValueError("Each book must be an object.")
                if not {"title", "author", "year"}.issubset(item):
                    raise ValueError("Each book must include title, author, and year.")
                if not isinstance(item["title"], str) or not isinstance(
                    item["author"], str
                ):
                    raise ValueError("Book titles and authors must be strings.")
                if not isinstance(item["year"], int) or isinstance(item["year"], bool):
                    raise ValueError("Book years must be integers.")
                if "read" in item and not isinstance(item["read"], bool):
                    raise ValueError("Book read status must be a boolean.")

                loaded_books.append(Book(**item))

            self.books = loaded_books
        except FileNotFoundError:
            self.books = []
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Warning: data.json is invalid. Starting with empty collection.")
            self.books = []

    def save_books(self) -> None:
        """Save the current book collection to JSON."""
        with Path(DATA_FILE).open("w", encoding="utf-8") as file:
            json.dump([asdict(b) for b in self.books], file, indent=2)

    def add_book(self, title: str, author: str, year: int) -> Book:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book title must not be empty.")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Book author must not be empty.")
        current_year = datetime.now().year
        if (
            not isinstance(year, int)
            or isinstance(year, bool)
            or not 1 <= year <= current_year
        ):
            raise ValueError(f"Year must be between 1 and {current_year}, inclusive.")

        title = title.strip()
        author = author.strip()
        book = Book(title=title, author=author, year=year)
        self.books.append(book)
        self.save_books()
        return book

    def list_books(self) -> List[Book]:
        return self.books

    def find_book_by_title(self, title: str) -> Optional[Book]:
        normalized_title = title.strip().lower()
        for book in self.books:
            if book.title.lower() == normalized_title:
                return book
        return None

    def mark_as_read(self, title: str) -> bool:
        book = self.find_book_by_title(title)
        if book:
            book.read = True
            self.save_books()
            return True
        return False

    def remove_book(self, title: str) -> bool:
        """Remove a book by title."""
        book = self.find_book_by_title(title)
        if book:
            self.books.remove(book)
            self.save_books()
            return True
        return False

    def find_by_author(self, author: str) -> List[Book]:
        """Find all books by a given author."""
        normalized_author = author.strip().lower()
        return [b for b in self.books if b.author.strip().lower() == normalized_author]

    def find_by_year_range(self, start_year: int, end_year: int) -> List[Book]:
        """Find books published between two years, inclusive."""
        current_year = datetime.now().year
        if (
            start_year < 1
            or end_year < 1
            or start_year > current_year
            or end_year > current_year
        ):
            raise ValueError(
                f"Years must be between 1 and {current_year}, inclusive."
            )
        if start_year > end_year:
            raise ValueError("Start year must not be greater than end year.")

        return [b for b in self.books if start_year <= b.year <= end_year]
