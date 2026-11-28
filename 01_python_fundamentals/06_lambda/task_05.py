""" Фабрика функций для фильтрации данных """
from typing import Any

operator = {
    "gt": lambda a, b: a > b,
    "lt": lambda a, b: a < b,
    "eq": lambda a, b: a == b,
    "ne": lambda a, b: a != b,
    "ge": lambda a, b: a >= b,
    "le": lambda a, b: a <= b
}

users = [
    {"id": 1, "name": "Alex", "age": 25, "salary": 3000},
    {"id": 2, "name": "Maria", "age": 30, "salary": 5000},
    {"id": 3, "name": "John", "age": 22, "salary": 2500},
    {"id": 4, "name": "Anna", "age": 35, "salary": 7000},
    {"id": 5, "name": "David", "age": 28, "salary": 4500}
]


def single_filter(field: str, op: str, value: Any):
    return lambda item: operator[op](item[field], value)  # Возвращаем функцию,
    # которая принимает в качестве параметра
    # словарь и возвращает: bool


def combine_filter(*filters):
    return lambda item: all([func(item) for func in filters])


age_filter = single_filter("age", "gt", 26)
salary_filter = single_filter("salary", "lt", 6000)
combined = combine_filter(age_filter, salary_filter)
print(list(filter(combined, users)))
