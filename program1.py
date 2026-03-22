def is_ukrainian(word):
    return any('а' <= c.lower() <= 'я' or c.lower() in 'іїєґ' for c in word)

def sort_words(words):
    return sorted(words, key=lambda w: (not is_ukrainian(w), w.lower()))

with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("Початковий текст:")
print(text)

words = text.split()

sorted_words = sort_words(words)

print("\nВідсортований текст:")
print(sorted_words)