"""Учебный калькулятор для демонстрации работы с Git."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def main() -> None:
    print("Калькулятор: сложение, вычитание, умножение, деление")
    a = float(input("Первое число: "))
    op = input("Операция (+ - * /): ").strip()
    b = float(input("Второе число: "))
    operations = {"+": add, "-": subtract, "*": multiply, "/": divide}
    if op not in operations:
        raise ValueError(f"Неизвестная операция: {op}")
    print(f"Результат: {operations[op](a, b)}")


if __name__ == "__main__":
    main()
