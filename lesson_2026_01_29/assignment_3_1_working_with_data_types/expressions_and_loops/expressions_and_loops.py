"""Реалізуйте функцію, яка приймає число і виводить "Парне", якщо число парне, і "Непарне", якщо непарне."""

def parity_check_using_operator(numb: int) -> None:
    if numb % 2 == 0:
        print("even")
    else:
        print("odd")


def parity_check_using_ternary(numb: int) -> None:
    print("even" if numb % 2 == 0 else "odd")


def parity_check_using_bitwise(numb: int) -> None:
    print("even" if numb & 2 == 0 else "odd")


parity_check_using_operator(7)
parity_check_using_ternary(10)
parity_check_using_bitwise(3)
print("#*" * 100)


"""Створіть функцію, яка приймає список чисел і повертає новий список, що містить тільки парні числа."""

def get_even_numbers_in_list_using_comprehension(numList: list) -> list:
    res = [val for val in numList if val % 2 == 0]
    return res


def get_even_numbers_in_list_using_filter(numList: list) -> list:
    res = list(filter(lambda val: val % 2 == 0, numList))
    return res


def get_even_numbers_in_list_using_loop(numList: list) -> list:
    res = []
    for val in numList:
        if val % 2 == 0:
            res.append(val)
    return res


def get_even_numbers_in_list_using_operator(numList: list) -> list:
    res = [val for val in numList if val & 1 == 0]
    return res


print(get_even_numbers_in_list_using_comprehension([2, 4, 3, 8, 10, 11]))
print(get_even_numbers_in_list_using_filter([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))
print(get_even_numbers_in_list_using_loop([1, 2, 8, 9, 10]))
print(get_even_numbers_in_list_using_operator([1, 2, 8, 9, 10]))
