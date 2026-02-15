"""Функція приймає параметр (число) і якщо парне, видає слово “парне”, якщо ні - то “не парне”."""


def print_even_number_using_modulo(num: int) -> None:
    is_even = lambda val: val % 2 == 0
    if is_even(num):
        print("even")
    else:
        print("odd")


def print_even_number_using_bitwise(num: int) -> None:
    is_even = lambda val: not (val & 1)
    if is_even(num):
        print("even")
    else:
        print("odd")


def print_even_number_ternary(num: int) -> None:
    print("even" if num % 2 == 0 else "odd")


print_even_number_using_modulo(7)
print_even_number_using_bitwise(8)
print_even_number_ternary(10)
