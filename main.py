from stats import count_characters, count_words, get_sorted_character_list


def main():
    print("============ BOOKBOT ============")
    text = get_book_text("./books/frankenstein.txt")

    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(text)} total words")

    print("--------- Character Count -------")
    char_dict = count_characters(text)
    characters = get_sorted_character_list(char_dict)
    pretty_print_character_count(characters)
    print("============= END ===============")


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def pretty_print_character_count(characters):
    str = ""

    for dict in characters:
        char, num = dict["char"], dict["num"]
        if char.isalpha():
            str += f"{char}: {num}\n"

    print(str)


main()
