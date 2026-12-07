from typing import List, Tuple

import pytest

from src.masks import get_mask_account, get_mask_card_number


@pytest.fixture
def valid_card_numbers() -> List[Tuple[str, str]]:
    """Фикстура для валидных номеров карт."""
    return [
        ("7000792289606361", "7000 79** **** 6361"),
        ("1234567890123456", "1234 56** **** 3456"),
        ("  1234-5678 9012-3456  ", "1234 56** **** 3456"),  # Пробелы и дефисы
        ("1234 5678 9012 3456", "1234 56** **** 3456"),  # Пробелы
    ]


@pytest.fixture
def invalid_card_numbers() -> List[Tuple[str, str]]:
    """Фикстура для невалидных номеров карт."""
    return [
        ("12345", "ValueError"),  # Слишком короткий номер
        ("12345678901234567", "ValueError"),  # Слишком длинный номер
        ("1234abcd5678efgh", "ValueError"),  # Недостаточно цифр
        ("", "ValueError"),  # Пустая строка
    ]


@pytest.fixture
def valid_account_numbers() -> List[Tuple[str, str]]:
    """Фикстура для валидных номеров счетов."""
    return [
        ("73654108430135874305", "**4305"),
        ("1234567890", "**7890"),
        ("  73654108430135874305  ", "**4305"),  # Пробелы по краям
        ("12", "**12"),  # Короткий номер
        ("1", "**1"),  # Очень короткий номер
        ("", "**"),  # Пустая строка
    ]


# Тесты для get_mask_card_number


@pytest.mark.parametrize(
    "input_str, expected",
    [
        ("7000792289606361", "7000 79** **** 6361"),
        ("1234567890123456", "1234 56** **** 3456"),
        ("  1234-5678 9012-3456  ", "1234 56** **** 3456"),  # Пробелы и дефисы
        ("1234 5678 9012 3456", "1234 56** **** 3456"),  # Пробелы
    ],
)
def test_get_mask_card_number_valid(
    valid_card_numbers: List[Tuple[str, str]],
    input_str: str,
    expected: str,
) -> None:
    """Проверка корректного маскирования валидных номеров карт."""
    assert get_mask_card_number(input_str) == expected


@pytest.mark.parametrize(
    "input_str, expected_exception",
    [
        ("12345", "ValueError"),
        ("12345678901234567", "ValueError"),
        ("1234abcd5678efgh", "ValueError"),
        ("", "ValueError"),
    ],
)
def test_get_mask_card_number_invalid(
    invalid_card_numbers: List[Tuple[str, str]],
    input_str: str,
    expected_exception: str,
) -> None:
    """Проверка выброса ошибки при невалидных номерах карт."""
    with pytest.raises(eval(expected_exception)):
        get_mask_card_number(input_str)


# Тесты для get_mask_account


@pytest.mark.parametrize(
    "input_str, expected",
    [
        ("73654108430135874305", "**4305"),
        ("1234567890", "**7890"),
        ("  73654108430135874305  ", "**4305"),  # Пробелы по краям
        ("12", "**12"),  # Короткий номер
        ("1", "**1"),  # Очень короткий номер
        ("", "**"),  # Пустая строка
    ],
)
def test_get_mask_account_valid(
    valid_account_numbers: List[Tuple[str, str]],
    input_str: str,
    expected: str,
) -> None:
    """Проверка корректного маскирования валидных номеров счетов."""
    assert get_mask_account(input_str) == expected
