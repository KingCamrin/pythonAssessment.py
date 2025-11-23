import re
from collections import Counter
from typing import Optional

def count_specific_word(text: str, word: str) -> int:
	"""
	Count whole-word occurrences of `word` in `text`, case-insensitive.
	Returns 0 if no matches or if text/word is empty.
	"""
	if not text or not word:
		return 0
	
	# Using a for loop to iterate through words
	words = re.findall(r'\b\w+\b', text.lower())
	count = 0
	for w in words:
		if w == word.lower():
			count += 1
	return count

def identify_most_common_word(text: str) -> Optional[str]:
	"""
	Return the most common word in the text (lowercased), or None for empty input.
	Words are sequences of alphanumeric characters and underscore.
	"""
	if not text or not text.strip():
		return None
	words = re.findall(r'\b\w+\b', text.lower())
	if not words:
		return None
	return Counter(words).most_common(1)[0][0]

def calculate_average_word_length(text: str) -> float:
	"""
	Calculate average word length excluding punctuation and special characters.
	Returns 0.0 for empty input.
	"""
	if not text or not text.strip():
		return 0.0
	
	# Extract words using regex
	raw_words = re.findall(r'\b\w+\b', text)
	if not raw_words:
		return 0.0
	
	# Using a while loop to calculate total length
	total_length = 0
	word_count = 0
	i = 0
	while i < len(raw_words):
		clean_word = re.sub(r'[^A-Za-z0-9]', '', raw_words[i])
		total_length += len(clean_word)
		word_count += 1
		i += 1
	
	return float(total_length / word_count) if word_count > 0 else 0.0

def count_paragraphs(text: str) -> int:
	"""
	Count paragraphs defined as blocks separated by one or more empty lines.
	An empty string returns 1 per specification.
	"""
	if text is None or text == '':
		return 1
	# Split on two or more consecutive newlines (handles \r\n and \n)
	parts = [p for p in re.split(r'(?:\r?\n){2,}', text.strip()) if p.strip()]
	return len(parts) if parts else 1

def count_sentences(text: str) -> int:
	"""
	Count sentences based on ., !, ? delimiters. Empty string returns 1 per specification.
	"""
	if text is None or text.strip() == '':
		return 1
	# Split on sequences of sentence-ending punctuation and count non-empty fragments
	parts = [p for p in re.split(r'[.!?]+', text) if p.strip()]
	return len(parts) if parts else 1