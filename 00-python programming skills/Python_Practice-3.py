# %%
# Topic 3 Task 1 Basic Word_Frequency_Counter
def word_frequency(text):
    # Replace punctuation with spaces, then lowercase the text
    cleaned = "".join(ch if ch.isalnum() or ch.isspace() else " " for ch in text)
    counts = {}

    for word in cleaned.lower().split():
        # get() returns 0 for a new word, so we add 1 to it
        counts[word] = counts.get(word, 0) + 1

    return counts


# Test cases
print(word_frequency("the cat and the hat"))  # {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
print(word_frequency("Hello, hello! World.")) # {'hello': 2, 'world': 1}
print(word_frequency(""))                     # {}
