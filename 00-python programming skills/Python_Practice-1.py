# %% Cell 1
# Topic-1 (Strings and Text Processing)
# Task-1 Basic (Palindrome Checker)
def is_palindrome(text):
    # Keep only letters and digits, converted to lowercase
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    # Compare the cleaned text with its reverse
    return cleaned == cleaned[::-1]


# Test cases
print(is_palindrome("Racecar"))                        # True
print(is_palindrome("A man, a plan, a canal: Panama")) # True
print(is_palindrome("Python"))                         # False
print(is_palindrome(""))                               # True

# %% Cell 2
# Topic-1 (Strings and Text Processing)
# Task-2 Intermediate (Vowel and Consonant Counter)
def count_vowels_consonants(text):
    vowels = set("aeiou")
    counts = {"vowels": 0, "consonants": 0}

    for ch in text.lower():
        if not ch.isalpha():   # skip digits, spaces, and punctuation
            continue
        if ch in vowels:
            counts["vowels"] += 1
        else:
            counts["consonants"] += 1

    return counts


# Test cases
print(count_vowels_consonants("Hello World"))   # {'vowels': 3, 'consonants': 7}
print(count_vowels_consonants("Python 3.12!"))  # {'vowels': 1, 'consonants': 5}
print(count_vowels_consonants("123 !?"))         # {'vowels': 0, 'consonants': 0}
print(count_vowels_consonants(""))             
print(count_vowels_consonants("Sapan 5 Gupta"))



# %% 
