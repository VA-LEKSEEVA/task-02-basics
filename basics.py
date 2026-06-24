#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
task-02-basics/basics.py
Решение всех 10 задач по основам Python.
"""

import sys

# ------------------------------------------------------------
# 1. Переменные и типы
# ------------------------------------------------------------
def task1_variables():
    print("\n--- 1. Переменные и типы ---")
    name = "Иван"
    age = 25
    is_devops = True
    salary = 150_000.50

    print(f"{name}, {age} лет, доход: {salary} руб")
    print(type(name), type(age), type(is_devops), type(salary))

# ------------------------------------------------------------
# 2. FizzBuzz
# ------------------------------------------------------------
def task2_fizzbuzz():
    print("\n--- 2. FizzBuzz (1..30) ---")
    for i in range(1, 31):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

# ------------------------------------------------------------
# 3. Списки и срезы
# ------------------------------------------------------------
def task3_lists():
    print("\n--- 3. Списки и срезы ---")
    servers = ["web-1", "web-2", "db-1", "cache-1", "web-3"]

    print(servers[0])
    print(servers[-1])
    print(servers[1:4])
    print([s for s in servers if s.startswith("web")])
    print(len(servers))

    servers.append("monitor-1")
    servers.remove("cache-1")
    print(servers)

# ------------------------------------------------------------
# 4. Словари
# ------------------------------------------------------------
def task4_dicts():
    print("\n--- 4. Словари ---")
    server = {
        "name": "web-1",
        "ip": "10.0.0.1",
        "tags": ["frontend", "production"],
        "port": 80,
    }
    print(server["name"])
    print(server.get("nonexistent", "по умолчанию"))

    for key, value in server.items():
        print(f"{key} = {value}")

    server["healthy"] = True
    print(server)

# ------------------------------------------------------------
# 5. Функции и type hints
# ------------------------------------------------------------
def is_healthy(server: dict, threshold: int = 80) -> bool:
    cpu = server.get("cpu", 0)
    return cpu < threshold

def task5_functions():
    print("\n--- 5. Функции и type hints ---")
    print(is_healthy({"cpu": 50}))
    print(is_healthy({"cpu": 95}))
    print(is_healthy({"cpu": 75}, threshold=70))

# ------------------------------------------------------------
# 6. Исключения
# ------------------------------------------------------------
def safe_divide(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError:
        print("Делить на ноль нельзя!")
        return 0.0
    except TypeError as e:
        print(f"Неправильные типы: {e}")
        return 0.0

def task6_exceptions():
    print("\n--- 6. Исключения ---")
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))
    print(safe_divide(10, "abc"))

# ------------------------------------------------------------
# 7. Парсинг строк
# ------------------------------------------------------------
def parse_server_line(line: str) -> dict:
    parts = line.strip().split()
    return {
        "name": parts[0],
        "ip": parts[1],
        "port": int(parts[2]),
        "status": parts[3],
    }

def task7_parsing():
    print("\n--- 7. Парсинг строк ---")
    result = parse_server_line("web-1 10.0.0.1 80 healthy")
    print(result)

# ------------------------------------------------------------
# 8. Чтение строк из stdin
# ------------------------------------------------------------
def task8_stdin():
    print("\n--- 8. Чтение из stdin ---")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        print(f"got: {line}")

# ------------------------------------------------------------
# 9. Распаковка и *args/**kwargs
# ------------------------------------------------------------
def show(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

def task9_unpacking():
    print("\n--- 9. Распаковка ---")
    show(1, 2, 3, name="ivan", role="devops")

    first, *rest = [1, 2, 3, 4, 5]
    print(first, rest)

    config = {"host": "localhost", "port": 8080}
    def connect(host: str, port: int):
        print(f"connecting to {host}:{port}")
    connect(**config)

# ------------------------------------------------------------
# 10. Калькулятор как CLI
# ------------------------------------------------------------
def task10_calc():
    if len(sys.argv) != 4:
        print("Usage: calc.py <a> <op> <b>")
        sys.exit(1)
    a, op, b = sys.argv[1], sys.argv[2], sys.argv[3]
    a, b = float(a), float(b)
    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b)
    else:
        print(f"Unknown op: {op}")

# ------------------------------------------------------------
# Главный блок
# ------------------------------------------------------------
if __name__ == "__main__":
    if "--stdin" in sys.argv:
        task8_stdin()
        sys.exit(0)
    if len(sys.argv) == 4:
        task10_calc()
        sys.exit(0)

    task1_variables()
    task2_fizzbuzz()
    task3_lists()
    task4_dicts()
    task5_functions()
    task6_exceptions()
    task7_parsing()
    task9_unpacking()

    print("\n✅ Все задачи (кроме 8 и 10) выполнены.")
    print("Для задачи 8 запустите: echo -e 'hello\nworld' | python3 basics.py --stdin")
    print("Для задачи 10 запустите: python3 basics.py 10 + 5")