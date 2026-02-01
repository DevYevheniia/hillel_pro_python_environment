from itertools import chain

"""Напишіть функцію, яка приймає дві множини і повертає їхнє об'єднання."""

def union_of_sets_using_union(set1: set, set2: set) -> set:
    union_sets = set1.union(set2)
    return union_sets


def union_of_sets_using_update(set1: set, set2: set) -> set:
    set3 = set1.copy()
    set3.update(set2)
    return set3


def union_of_sets_using_chain(set1: set, set2: set) -> set:
    set3 = set()
    for item in chain(set1, set2):
        set3.add(item)
    return set3


def union_of_sets_using_unpacking(set1: set, set2: set) -> set:
    return {*set1, *set2}


print(union_of_sets_using_union({1, 2, 3}, {4, 5, 6}))
print(union_of_sets_using_update({1, 2, 3}, {4, 5, 6}))
print(union_of_sets_using_chain({1, 2, 3}, {4, 5, 6}))
print(union_of_sets_using_unpacking({1, 2, 3}, {4, 5, 6}))
print("#*" * 100)



"""Створіть функцію, яка перевіряє, чи є одна множина підмножиною іншої."""

def is_subset_using_issubset(subset: set, superset: set) -> bool:
    return subset.issubset(superset)


def is_subset_using_operator(subset: set, superset: set) -> bool:
    return subset <= superset


def is_subset_using_difference(subset: set, superset: set) -> bool:
    return not (subset - superset)


print(is_subset_using_issubset({4, 1, 3, 5}, {6, 0, 4, 1, 5, 3}))
print(is_subset_using_operator({4, 1, 3, 5}, {6, 0, 4, 1, 5, 3}))
print(is_subset_using_difference({4, 1, 3, 5}, {6, 0, 4, 1, 5, 3}))
