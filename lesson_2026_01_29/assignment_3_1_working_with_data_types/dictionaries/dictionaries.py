from collections import ChainMap
from typing import Any

"""Створіть функцію, яка приймає словник і виводить всі ключі цього словника."""

def all_keys_using_list(dict_obj: dict) -> None:
    print(list(dict_obj))


def keys_using_list_comprehension(dict_obj: dict) -> None:
    d = [key for key in dict_obj]
    print(d)


def keys_using_unpacking_operator(dict_obj: dict) -> None:
    d = [*dict_obj]
    print(d)


all_keys_using_list({'a': 1, 'b': 2, 'c': 3})
keys_using_list_comprehension({'a': 1, 'b': 2, 'c': 3})
keys_using_unpacking_operator({'a': 1, 'b': 2, 'c': 3})
print("#*" * 100)



"""Реалізуйте функцію, яка приймає два словники і повертає новий словник, який є об'єднанням обох словників."""

def merging_dictionaries_using_unpacking(dict_obj1: dict, dict_obj2: dict) -> dict[Any, Any]:
    unpack = {**dict_obj1, **dict_obj2}
    return unpack


def merging_dictionaries_using_update(dict_obj1: dict, dict_obj2: dict) -> dict[Any, Any]:
    dict_obj3 = dict_obj1.copy()
    dict_obj3.update(dict_obj2)
    return dict_obj3


def merging_dictionaries_using_loop(dict_obj1: dict, dict_obj2: dict) -> dict[Any, Any]:
    dict_obj3 = dict_obj1.copy()
    for key, value in dict_obj2.items():
        dict_obj3[key] = value
    return dict_obj3


def merging_dictionaries_using_chain_map(dict_obj1: dict, dict_obj2: dict) -> dict[Any, Any]:
    dict_obj3 = ChainMap(dict_obj1, dict_obj2)
    return dict(dict_obj3)


print(merging_dictionaries_using_unpacking({'x': 1, 'y': 2}, {'y': 3, 'z': 4}))
print(merging_dictionaries_using_update({'x': 1, 'y': 2}, {'y': 3, 'z': 4}))
print(merging_dictionaries_using_loop({'x': 1, 'y': 2}, {'y': 3, 'z': 4}))
print(merging_dictionaries_using_chain_map({'x': 1, 'y': 2}, {'y': 3, 'z': 4}))
