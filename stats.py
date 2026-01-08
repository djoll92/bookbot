def get_words_count(book_content):
	words_array = book_content.split()
	return len(words_array)


def get_characters_count(book_content):
	char_dict = {}
	for c in book_content:
		c = c.lower()
		if c in char_dict:
			char_dict[c] += 1
		else:
			char_dict[c] = 1
	return char_dict


def sort_on(items):
	return items["num"]

def get_sorted_characters_count(char_dict):
	result = []
	for c in char_dict:
		result.append({"char": c, "num" : char_dict[c]})
	result.sort(reverse=True, key=sort_on)
	return result