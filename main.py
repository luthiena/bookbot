contents = ""

def get_book_text(path_to_file):
    """Reads and returns the contents of a book file."""
    try:
        with open(path_to_file) as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{path_to_file}' not found.")
        return None

def main():
     get_book_text("books/frankenstein.txt")
     print(get_book_text)

main()