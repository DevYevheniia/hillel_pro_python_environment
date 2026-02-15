import math

"""Реалізуйте функцію, яка приймає число і повертає його квадрат."""

def square_using_power_operator(number: int) -> int:
    return number ** 2


def square_using_pow(number: int) -> int:
    return pow(number, 2)


def square_using_multiplication(number: int) -> int:
    return number * number


def square_using_math_pow(number: int) -> float:
    return math.pow(number, 2)


print(square_using_power_operator(2))
print(square_using_pow(3))
print(square_using_multiplication(4))
print(square_using_math_pow(5))
print("#*" * 100)



"""Створіть функцію, яка приймає два числа і повертає їхню суму."""

def add_two_numbers(num1: int, num2: int) -> int:
    return num1 + num2


def sum_two_numbers_using_builtin(num1: int, num2: int) -> int:
    return sum([num1, num2])


print(add_two_numbers(2, 2))
print(sum_two_numbers_using_builtin(2, 2))
print("#*" * 100)



"""Створіть функцію яка приймає 2 числа типу int,
 виконує операцію ділення та повертає цілу частину і залишок."""


def get_quotient_and_remainder_manual(num1: int, num2: int) -> tuple[int, int]:
    return num1 // num2, num1 % num2


def get_quotient_and_remainder_divmod(num1: int, num2: int) -> tuple[int, int]:
    return divmod(num1, num2)


quotient, remainder = get_quotient_and_remainder_manual(17, 5)

quotient, remainder = get_quotient_and_remainder_manual(17, 5)
print(f"Ціла частина: {quotient}, Залишок: {remainder}")

quotient, remainder = get_quotient_and_remainder_divmod(17, 5)
print(f"Ціла частина: {quotient}, Залишок: {remainder}")
