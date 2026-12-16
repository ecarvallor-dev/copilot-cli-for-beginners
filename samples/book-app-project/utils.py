from datetime import datetime

from books import Book

def print_menu() -> None:
    print("\n📚 Book Collection App")
    print("1. Add a book")
    print("2. List books")
    print("3. Mark book as read")
    print("4. Remove a book")
    print("5. Exit")


def get_user_choice() -> str:
    valid_choices = {"1", "2", "3", "4", "5"}

    while True:
        choice = input("Choose an option (1-5): ").strip()
        if not choice:
            print("Choice cannot be empty.")
            continue
        if not choice.isdigit():
            print("Choice must be numeric.")
            continue
        if choice in valid_choices:
            return choice
        print("Invalid choice. Enter a number from 1 to 5.")


def get_book_details() -> tuple[str, str, int]:
    """Prompt the user for validated book details.

    Parameters:
        This function takes no parameters.

    Raises:
        This function does not raise exceptions directly. Invalid text and
        publication-year values are rejected through repeated prompts.

    Returns:
        tuple[str, str, int]: A tuple containing the trimmed book title,
        trimmed author name, and validated publication year.

    User input validation:
        The title and author must not be empty or whitespace-only.
        The publication year must be a numeric value between 1 and the
        current year, inclusive.
    """
    while True:
        title = input("Enter book title: ").strip()
        if title:
            break
        print("Book title cannot be empty.")

    while True:
        author = input("Enter author: ").strip()
        if author:
            break
        print("Author cannot be empty.")

    current_year = datetime.now().year
    while True:
        year_input = input("Enter publication year: ").strip()
        try:
            year = int(year_input)
        except ValueError:
            print("Invalid year. Enter a number.")
            continue

        if 1 <= year <= current_year:
            break
        print(f"Year must be between 1 and {current_year}.")

    return title, author, year


def print_books(books: list[Book] | None) -> None:
    if not books:
        print("No books in your collection.")
        return

    print("\nYour Books:")
    for index, book in enumerate(books, start=1):
        status = "✅ Read" if book.read else "📖 Unread"
        print(f"{index}. {book.title} by {book.author} ({book.year}) - {status}")
