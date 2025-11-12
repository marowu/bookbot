from collections import Counter

def count_words(text: str):
    return len(text.split())

def count_letters_case_insensitive(text: str):
    return dict(Counter(text.lower()))

def count_letters_case_insensitive_sorted(text: str):
    def sorting_key(item: dict):
        return item["num"]

    counter = Counter(text.lower())
    x = [{"char": letter, "num": count} for letter,count in counter.items() if letter.isalpha()]
    x.sort(reverse=True, key=sorting_key)
    return x
