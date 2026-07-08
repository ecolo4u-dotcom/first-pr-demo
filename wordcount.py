def word_count(text):
    """Count occurrences of each word in text, case-insensitively."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:\"'()")
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    import sys

    text = sys.stdin.read()
    for word, count in sorted(word_count(text).items()):
        print(f"{word}: {count}")
