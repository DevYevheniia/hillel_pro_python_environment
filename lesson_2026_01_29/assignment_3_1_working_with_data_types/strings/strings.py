"""Напишіть функцію, яка приймає рядок і повертає його довжину:"""

def get_string_length_using_len(string: str) -> int:
    return len(string)


def get_string_length_using_loop(string: str) -> int:
    count = 0
    for char in string:
        count += 1
    return count


def get_string_length_using_enumerate(string: str) -> int:
    count = 0
    for i, ch in enumerate(string):
        count += 1
    return count


def get_string_length_using_count_hack(string: str) -> int:
    return string.count("") - 1


print(get_string_length_using_len("Hello World!"))
print(get_string_length_using_loop("Hello World!"))
print(get_string_length_using_enumerate("Hello World!"))
print(get_string_length_using_count_hack("Hello World!"))
print("#*" * 100)



"""Створіть функцію, яка приймає два рядки і повертає об'єднаний рядок."""


def concatenate_strings_using_join(str1: str, str2: str) -> str:
    return " ".join([str1, str2])


def concatenate_strings_using_plus(str1: str, str2: str) -> str:
    return str1 + " " + str2


def concatenate_strings_using_fstring(str1: str, str2: str) -> str:
    return f"{str1} {str2}"


def concatenate_strings_using_format(str1: str, str2: str) -> str:
    return "{} {}".format(str1, str2)


print(concatenate_strings_using_plus("Hello", "World!"))
print(concatenate_strings_using_join("Hello", "World!"))
print(concatenate_strings_using_fstring("Hello", "World!"))
print(concatenate_strings_using_format("Hello", "World!"))
