number = int(input("Enter a five-digit integer: "))

if number < 10000 or number > 99999:
    print("Error: Number must be five digits.")
else:
    a = number // 10000
    b = (number % 10000) // 1000
    c = (number % 1000) // 100
    d = (number % 100) // 10
    e = number % 10

    if a == e and b == d:
        print(f"{number} is a palindrome!")
    else:
        print(f"{number} is not a palindrome.")

print("")



# 🔄 Mini Project: Palindrome Checker & Analyzer
# 🎯 Project Objective

# Students will create a Python program that:
# Checks if a number, word, or phrase is a palindrome.
# Works for any-length input.
# Ignores spaces, punctuation, and capitalization for phrases.
# Allows checking multiple inputs.
# Tracks total palindromes and non-palindromes.
# (Optional) Displays results visually.


import string

palindrome_count = 0
non_palindrome_count = 0

print("Enter numbers, words, or phrases to check for palindromes.")
print("Type 'STOP' to end.\n")

while True:
    user_input = input("Enter input: ")
    if user_input.upper() == "STOP":
        break

    # Remove spaces and punctuation, convert to lowercase
    cleaned = ''.join(char.lower() for char in user_input if char.isalnum())

    # Check if palindrome
    if cleaned == cleaned[::-1]:
        print(f"'{user_input}' is a palindrome!\n")
        palindrome_count += 1
    else:
        print(f"'{user_input}' is not a palindrome.\n")
        non_palindrome_count += 1

# Summary
print("=== Summary ===")
print(f"Total palindromes: {palindrome_count}")
print(f"Total non-palindromes: {non_palindrome_count}")
