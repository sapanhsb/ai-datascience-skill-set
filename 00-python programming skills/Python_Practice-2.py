# Topic 2 (Lists and Tuples)

# %% 
# Cell 1
# Task -1 (Basic) (Even Squares)

def even_squares(numbers):
    # Keep only even numbers, then square each one
    return [n ** 2 for n in numbers if n % 2 == 0]


# Test cases
print(even_squares([1, 2, 3, 4, 5, 6]))  # [4, 16, 36]
print(even_squares([1, 3, 5]))           # []
print(even_squares([-2, 0, 7]))          # [4, 0]
print(even_squares([]))                  # []

# %%
# Cell 2
# Task -2 (Intermediate) (Nested List Flatenner)

def flatten(nested):
    flat = []
    for item in nested:
        if isinstance(item, list):
            # Recurse into the sublist and extend the result with its values
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


# Test cases
print(flatten([1, [2, [3, 4]], 5]))   # [1, 2, 3, 4, 5]
print(flatten([[1, 2], [3], []]))     # [1, 2, 3]
print(flatten([["a", ["b"]], "c"]))   # ['a', 'b', 'c']
print(flatten([]))                    # []


# %%
# Cell 3
# Task -3 (Advanced) (Multi Key Sorting)

def sort_students(students):
    # Sort key: grade descending (negated), then age ascending, then name ascending
    return sorted(students, key=lambda s: (-s[1], s[2], s[0]))


# Test cases
print(sort_students([("Ana", 85, 20), ("Ben", 90, 22), ("Cara", 85, 19)]))
# [('Ben', 90, 22), ('Cara', 85, 19), ('Ana', 85, 20)]

print(sort_students([("Zed", 70, 21), ("Amy", 70, 21)]))
# [('Amy', 70, 21), ('Zed', 70, 21)]

print(sort_students([]))  # []
