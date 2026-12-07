from typing import Any, Dict, List

import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


@pytest.fixture
def transactions_sample() -> List[Dict[str, Any]]:
    """Фикстура со списком транзакций разного типа."""
    return [
        {
            "id": 1,
            "operationAmount": {"amount": "100", "currency": {"code": "USD", "name": "USD"}},
            "description": "Перевод организации",
        },
        {
            "id": 2,
            "operationAmount": {"amount": "200", "currency": {"code": "EUR", "name": "EUR"}},
            "description": "Перевод со счета на счет",
        },
        {
            "id": 3,
            "operationAmount": {"amount": "300", "currency": {"code": "USD", "name": "USD"}},
            "description": "Перевод со счета на счет",
        },
        {
            "id": 4,
            "operationAmount": {"amount": "400", "currency": {"code": "RUB", "name": "RUB"}},
            "description": "Перевод с карты на карту",
        },
        {"id": 5, "description": "Операция без amount"},
        {"id": 6, "operationAmount": {"amount": "500"}, "description": "Операция без currency"},
    ]


@pytest.fixture
def empty_transactions() -> List[Dict[str, Any]]:
    """Пустой список транзакций."""
    return []


@pytest.mark.parametrize(
    "currency_code, expected_ids",
    [
        ("USD", [1, 3]),
        ("EUR", [2]),
        ("RUB", [4]),
        ("GBP", []),  # Валюта отсутствует
    ],
)
def test_filter_by_currency_various(
    transactions_sample: List[Dict[str, Any]],
    currency_code: str,
    expected_ids: List[int],
) -> None:
    """Проверка фильтрации по разным валютам."""
    result = list(filter_by_currency(transactions_sample, currency_code))
    actual_ids = [t["id"] for t in result]
    assert actual_ids == expected_ids


def test_filter_by_currency_empty(empty_transactions: List[Dict[str, Any]]) -> None:
    """Генератор корректно работает с пустым списком."""
    result = list(filter_by_currency(empty_transactions, "USD"))
    assert result == []


def test_filter_by_currency_no_matches(transactions_sample: List[Dict[str, Any]]) -> None:
    """Нет транзакций в заданной валюте — генератор возвращает пустой результат."""
    result = list(filter_by_currency(transactions_sample, "JPY"))
    assert result == []


@pytest.mark.parametrize(
    "transactions_fixture_name, expected_count",
    [
        ("transactions_sample", 6),
        ("empty_transactions", 0),
    ],
)
def test_transaction_descriptions_count(
    request: pytest.FixtureRequest,
    transactions_fixture_name: str,
    expected_count: int,
) -> None:
    """Проверяем количество возвращаемых описаний."""
    transactions = request.getfixturevalue(transactions_fixture_name)
    descriptions = list(transaction_descriptions(transactions))
    assert len(descriptions) == expected_count


def test_transaction_descriptions_content(transactions_sample: List[Dict[str, Any]]) -> None:
    """Проверяем корректность возвращаемых описаний."""
    descriptions = list(transaction_descriptions(transactions_sample))
    expected = [
        "Перевод организации",
        "Перевод со счета на счет",
        "Перевод со счета на счет",
        "Перевод с карты на карту",
        "Операция без amount",
        "Операция без currency",
    ]
    assert descriptions == expected


@pytest.mark.parametrize(
    "start, end, expected",
    [
        (
            1,
            5,
            [
                "0000 0000 0000 0001",
                "0000 0000 0000 0002",
                "0000 0000 0000 0003",
                "0000 0000 0000 0004",
                "0000 0000 0000 0005",
            ],
        ),
        (0, 0, []),  # Вне диапазона
        (1, 1, ["0000 0000 0000 0001"]),
    ],
)
def test_card_number_generator_range(start: int, end: int, expected: List[str]) -> None:
    """Проверка генерации номеров карт в разных диапазонах."""
    result = list(card_number_generator(start, end))
    assert result == expected


def test_card_number_formatting() -> None:
    """Проверяем форматирование номера карты."""
    card = next(card_number_generator(12345, 12345))
    assert len(card) == 19
    assert card[4] == " " and card[9] == " " and card[14] == " "
    digits = card.replace(" ", "")
    assert digits.isdigit() and len(digits) == 16


def test_card_number_generator_large_range() -> None:
    """Проверяем, что генератор не падает при большом диапазоне (берём первые 3 значения)."""
    gen = card_number_generator(1, 1000000)
    first_three = [next(gen) for _ in range(3)]
    assert first_three == ["0000 0000 0000 0001", "0000 0000 0000 0002", "0000 0000 0000 0003"]
