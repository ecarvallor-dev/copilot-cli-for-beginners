import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import utils


def test_get_user_choice_retries_invalid_input(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    answers = iter(["", "invalid", "6", "3"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    choice = utils.get_user_choice()

    assert choice == "3"
    output = capsys.readouterr().out
    assert "Choice cannot be empty." in output
    assert "Choice must be numeric." in output
    assert "Invalid choice" in output


def test_get_book_details_retries_invalid_values(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    answers = iter(["   ", "Dune", "", "Frank Herbert", "invalid", "1965"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    title, author, year = utils.get_book_details()

    assert title == "Dune"
    assert author == "Frank Herbert"
    assert year == 1965
    assert "Book title cannot be empty." in capsys.readouterr().out


def test_print_books_handles_none(
    capsys: pytest.CaptureFixture[str],
) -> None:
    utils.print_books(None)

    assert "No books" in capsys.readouterr().out
