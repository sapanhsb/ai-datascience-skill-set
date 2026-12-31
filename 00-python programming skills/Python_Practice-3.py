# %%
# Topic 3 Dictionaries and Sets Task 1 Basic Word_Frequency_Counter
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

#%%
# Topic 3 Dictionaries and Sets Task 2 Intermediate Group_Students_by_Grade

def group_by_grade(students):
    groups = {}

    for name, grade in students:
        # If this grade has no list yet, create an empty one, then add the name
        groups.setdefault(grade, []).append(name)

    return groups


# Test cases
print(group_by_grade([("Ana", "A"), ("Ben", "B"), ("Cara", "A")]))
# {'A': ['Ana', 'Cara'], 'B': ['Ben']}

print(group_by_grade([("Zed", "C")]))  # {'C': ['Zed']}
print(group_by_grade([]))              # {}


# %%
# Topic 3 Dictionaries and Sets Task 3 Advanced Duplicate_FInder

def find_duplicates(items):
    seen = set()        # Values we have already encountered once
    duplicates = set()  # Values we have encountered more than once

    for item in items:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)

    return sorted(duplicates)


# Test cases
print(find_duplicates([1, 2, 3, 2, 4, 1, 1]))  # [1, 2]
print(find_duplicates(["a", "b", "c"]))        # []
print(find_duplicates(["x", "y", "x", "x"]))   # ['x']
print(find_duplicates([]))                     # []
