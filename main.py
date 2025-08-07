import sys

from stats import count_characters, count_words, get_sorted_character_list


def main():
    arguments = sys.argv
    if len(arguments) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = arguments[1]
    text = get_book_text(book_path)
    word_count = count_words(text)
    char_dict = count_characters(text)
    sorted_characters = get_sorted_character_list(char_dict)
    pretty_print_result(word_count, sorted_characters, book_path)


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def pretty_print_result(word_count, character_count, book_path):
    character_count_str = ""

    for dict in character_count:
        char, num = dict["char"], dict["num"]
        if char.isalpha():
            character_count_str += f"{char}: {num}\n"

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print(character_count_str)
    print("--------- Character Count -------")
    print("============= END ===============")


main()
