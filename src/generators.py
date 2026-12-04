from typing import List, Dict, Any, Iterator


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
