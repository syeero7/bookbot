from stats import count_characters, count_words, get_sorted_character_list


def main():
    text = get_book_text("./books/frankenstein.txt")
    word_count = count_words(text)
    char_dict = count_characters(text)
    sorted_characters = get_sorted_character_list(char_dict)
    pretty_print_result(word_count, sorted_characters)


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def pretty_print_result(word_count, character_count):
    character_count_str = ""

    for dict in character_count:
        char, num = dict["char"], dict["num"]
        if char.isalpha():
            character_count_str += f"{char}: {num}\n"

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print(character_count_str)
    print("--------- Character Count -------")
    print("============= END ===============")


main()
