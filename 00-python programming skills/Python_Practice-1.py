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
print(count_vowels_consonants(""))               # {'vowels': 0, 'consonants': 0}
print(count_vowels_consonants("Sapan Gupta"))    # {'vowels': 3, 'consonants': 7}

# %% Cell 3
# Topic-1 (Strings and Text Processing)
# Task-3 Advanced (Caesar Cipher)
def caesar_cipher(text, shift):
    shift = shift % 26          # Normalize, so shifts like 29 or -3 work
    result = []

    for ch in text:
        if ch.isalpha():
            # Pick the alphabet start ('A' or 'a') to keep the original case
            base = ord("A") if ch.isupper() else ord("a")
            # Shift within 0-25, wrap around, then convert back to a character
            shifted = (ord(ch) - base + shift) % 26
            result.append(chr(base + shifted))
        else:
            result.append(ch)   # Leave spaces, digits, and punctuation alone

    return "".join(result)


# Test cases
print(caesar_cipher("Hello, World!", 3))   # Khoor, Zruog!
print(caesar_cipher("Khoor, Zruog!", -3))  # Hello, World!
print(caesar_cipher("xyz", 3))             # abc
print(caesar_cipher("Python 3.12", 0))     # Python 3.12
print(caesar_cipher("", 5))                # (empty string)
