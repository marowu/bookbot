import sys
import textwrap

from stats import count_words, count_letters_case_insensitive_sorted


def get_book_text(book_path: str):
    with open(book_path) as f:
        book_content = f.read()
    return book_content


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    

    path = sys.argv[1]
    book_text = get_book_text(path)
    sorted_letters = count_letters_case_insensitive_sorted(book_text)
    
    output = textwrap.dedent(f"""\
    ============ BOOKBOT ============
    Analyzing book found at {path}...
    ----------- Word Count ----------
    Found {count_words(book_text)} total words
    --------- Character Count -------""")
    print(output)
    [print(f"{x["char"]}: {x["num"]}") for x in sorted_letters]
    print("============= END ===============")

    
if __name__ == "__main__":
    main()