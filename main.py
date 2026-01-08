from stats import get_words_count, get_characters_count, get_sorted_characters_count
import sys

def get_books_text(filepath):
	with open(filepath) as file:
		file_contents = file.read()
	return file_contents
	

def main():
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	book_path = sys.argv[1]
	book_content = get_books_text(book_path)
	words_count = get_words_count(book_content)
	chars_count = get_characters_count(book_content)
	sorted_chars = get_sorted_characters_count(chars_count)

	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	print("----------- Word Count ----------")
	print(f"Found {words_count} total words")
	print("--------- Character Count -------")
	for char_dict in sorted_chars:
		if char_dict["char"].isalpha():
			char = char_dict["char"]
			count = char_dict["num"]
			print(f"{char}: {count}")
	print("============= END ===============")


main()