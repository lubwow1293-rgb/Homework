from typing import Any, Dict, Iterator, List


def filter_by_currency(transactions: List[Dict[str, Any]], currency_code: str) -> Iterator[Dict[str, Any]]:
    """
    Генератор, который фильтрует транзакции по коду валюты операции.

    Функция принимает список словарей-транзакций и код валюты (например, "USD").
    Возвращает итератор, который последовательно выдаёт только те транзакции,
    где валюта операции соответствует заданной.

    :param transactions: Список словарей с данными о транзакциях.
    :param currency_code: Код валюты для фильтрации (например, "USD", "EUR").
    :return: Итератор по отфильтрованным транзакциям.
    """
    for transaction in transactions:
        # Безопасно извлекаем валюту из вложенной структуры
        operation_amount = transaction.get("operationAmount")
        if not operation_amount:
            continue

        currency_info = operation_amount.get("currency")
        if not currency_info:
            continue

        code = currency_info.get("code")
        if code == currency_code:
            yield transaction


def transaction_descriptions(transactions: List[Dict[str, Any]]) -> Iterator[str]:
    """
    Генератор, который возвращает описание каждой операции по очереди.

    :param transactions: Список словарей с данными о транзакциях.
    :return: Итератор по описаниям операций.
    """
    for transaction in transactions:
        # Используем .get() для безопасности: если ключа нет — вернётся пустая строка
        yield transaction.get("description", "")


def card_number_generator(start: int, end: int) -> Iterator[str]:
    """
    Генератор номеров банковских карт в формате XXXX XXXX XXXX XXXX.

    :param start: Начальное значение диапазона (включительно).
    :param end: Конечное значение диапазона (включительно).
    :return: Итератор по строкам с номерами карт.
    """
    # Ограничиваем диапазон допустимыми значениями
    min_val = max(1, start)
    max_val = min(9999999999999, end)

    for num in range(min_val, max_val + 1):
        # Форматируем число как строку из 16 цифр с ведущими нулями
        formatted = f"{num:016d}"
        # Разбиваем на группы по 4 символа
        yield f"{formatted[:4]} {formatted[4:8]} {formatted[8:12]} {formatted[12:]}"
