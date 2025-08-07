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
