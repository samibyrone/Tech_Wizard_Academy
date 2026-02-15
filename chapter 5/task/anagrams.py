def generate_anagrams(s):
    """
    Generate all possible anagrams of a given string.
    Returns a list of anagrams and prints them.
    """
    anagrams = []

    if len(s) == 1:
        return [s]
    
    for i in range(len(s)):
        char = s[i]
        remaining = s[:i] + s[i+1:]
        for sub_anagram in generate_anagrams(remaining):
            anagram = char + sub_anagram
            if anagram not in anagrams: 
                anagrams.append(anagram)
    
    return anagrams

word = input("Enter a string to generate anagrams: ")
result = generate_anagrams(word)

print(f"\nAll possible anagrams of '{word}':")
for i, anagram in enumerate(result, 1):
    print(f"{i}. {anagram}")

print(f"\nTotal anagrams: {len(result)}")
