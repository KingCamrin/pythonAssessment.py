import re
from collections import Counter


def count_specific_word(text, word):
    """
    Count exact matches of a specific word in a string.
    Case-insensitive.
    """
    words = re.findall(r'\b\w+\b', text.lower())
    return words.count(word.lower())


def identify_most_common_word(text):
    """
    Identify the most common word in the string.
    Returns the word with the highest frequency.
    """
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words).most_common(1)[0][0] if words else None


def calculate_average_word_length(text):
    """
    Return the average word length as a float.
    """
    words = re.findall(r'\b\w+\b', text)
    if not words:
        return 0.0
    total_length = sum(len(w) for w in words)
    return total_length / len(words)


def count_paragraphs(text):
    """
    Count the number of paragraphs.
    A paragraph is defined as text separated by two newlines.
    """
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """
    Count the number of sentences based on punctuation (. ! ?)
    """
    sentences = re.split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])



def main():
    # While loop
    i = 0
    while i < 3:
        if i % 2 == 0:   # if/else conditional
            print(f"Iteration {i}: even number")
        else:
            print(f"Iteration {i}: odd number")
        i += 1

    # For loop
    for word in ["alpha", "beta", "gamma"]:
        print(f"Processing word: {word}")


if __name__ == "__main__":
    main()
