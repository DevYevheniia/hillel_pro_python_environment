import statistics
from collections import Counter
import numpy as np

"""Напишіть функцію для обчислення середнього значення списку чисел."""

def calculate_average_using_sum(numb: list[int | float]) -> float:
    average = sum(numb) / len(numb)
    return average


def calculate_average_using_loop(numb: list[int | float]) -> float:
    total = 0
    for val in numb:
        total += val
    average = total / len(numb)
    return average


def calculate_average_using_statistics(numb: list[int | float]) -> float:
    average = statistics.mean(numb)
    return average


def calculate_average_using_numpy(numb: list[int | float]) -> np.floating:
    average = np.average(numb)
    return average


print(calculate_average_using_sum([2, 4, 6, 8, 10]))
print(calculate_average_using_loop([2, 4, 6, 8, 10]))
print(calculate_average_using_statistics([2, 4, 6, 8, 10]))
print(calculate_average_using_numpy([2, 4, 6, 8, 10]))
print("#*" * 100)



"""Реалізуйте функцію, яка приймає два списки і повертає список, який містить спільні елементи обох списків."""

def find_common_elements_using_set_operator(list1: list, list2: list) -> list:
    res = list(set(list1) & set(list2))
    return res


def find_common_elements_using_intersection(list1: list, list2: list) -> list:
    res = list(set(list1).intersection(set(list2)))
    return res


def find_common_elements_using_counter(list1: list, list2: list) -> list:
    res = list((Counter(list1) & Counter(list2)).elements())
    return res


# Using List Comprehension
def find_common_elements_using_comprehension(list1: list, list2: list) -> list:
    res = [x for x in list1 if x in list2]
    return res


print(find_common_elements_using_set_operator([4, 9, 1, 17, 11, 26], [45, 11, 63, 28, 26]))
print(find_common_elements_using_intersection([4, 9, 1, 17, 11, 26], [45, 11, 63, 28, 26]))
print(find_common_elements_using_counter([4, 9, 1, 17, 11, 26], [45, 11, 63, 28, 26]))
print(find_common_elements_using_comprehension([4, 9, 1, 17, 11, 26], [45, 11, 63, 28, 26]))
