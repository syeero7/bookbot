from stats import count_characters, count_words


def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = count_words(text)
    print(f"{num_words} words found in the document")
    characters = count_characters(text)
    print(characters)


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


main()
