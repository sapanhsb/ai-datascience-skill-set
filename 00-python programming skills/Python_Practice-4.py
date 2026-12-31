# %%
# Topic 4 Functions Task 1 Basic Flexible Greeting

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# Test cases
print(greet("Ana"))                   # Hello, Ana!
print(greet("Ben", "Good morning"))   # Good morning, Ben!
print(greet("Cara", greeting="Hi"))   # Hi, Cara!
