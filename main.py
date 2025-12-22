import sys
from stats import get_num_words, get_chars_dict, get_sorted_dict


def main():
    # Check for correct CLI usage
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # Get book path from CLI arguments
    book_path = sys.argv[1]

    text = get_book_text(book_path)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")

    num_words = get_num_words(text)
    print(f"Found {num_words} total words")

    print("--------- Character Count -------")
    chars_dict = get_chars_dict(text)
    sorted_chars = get_sorted_dict(chars_dict)

    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")


def get_book_text(path):
    with open(path) as f:
        return f.read()


main()
