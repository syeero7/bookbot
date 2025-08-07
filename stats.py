def count_words(text):
    words = text.split()
    return len(words)


def count_characters(text):
    char_dict = {}

    for char in text:
        lower_char = char.lower()
        if lower_char not in char_dict:
            char_dict[lower_char] = 1
        else:
            char_dict[lower_char] += 1

    return char_dict


def sort_on(items):
    return items["num"]


def get_sorted_character_list(char_dict):
    char_list = []

    for char in char_dict:
        char_list.append({"char": char, "num": char_dict[char]})

    char_list.sort(reverse=True, key=sort_on)
    return char_list
