def interactive_letter_summary():
    """
    Interactive Mini-Project:
    - Students input multiple strings
    - Counts letters across all inputs
    - Checks if all letters of the alphabet appear
    - Prints results in a table
    """
    print("Welcome to the Interactive Letter Frequency Summarizer!")
    print("Enter each string and press Enter. Type 'done' when finished.\n")
    
    # Step 1: Collect user input
    all_strings = []
    while True:
        s = input("Enter a string (or 'done' to finish): ")
        if s.lower() == "done":
            break
        if s.strip() == "":
            print("Please enter a non-empty string.")
            continue
        all_strings.append(s)
    
    if not all_strings:
        print("No strings entered. Exiting.")
        return
    
    # Step 2: Combine strings and clean (letters only, lowercase)
    combined = ""
    ignored_count = 0
    for s in all_strings:
        for char in s:
            if char.isalpha():
                combined += char.lower()
            else:
                ignored_count += 1
    
    # Step 3: Count letter frequencies
    frequencies = {}
    for char in combined:
        if char in frequencies:
            frequencies[char] += 1
        else:
            frequencies[char] = 1
    
    # Step 4: Sort letters alphabetically for display
    sorted_letters = sorted(frequencies.items())
    
    # Step 5: Print table header
    print("\nLetter Frequency Summary (Combined Strings):")
    print(f"{'Letter':^6} | {'Frequency':^9}")
    print("-"*20)
    
    for letter, freq in sorted_letters:
        print(f"{letter:^6} | {freq:^9}")
    
    # Step 6: Check if all letters of the alphabet are present
    all_letters = set('abcdefghijklmnopqrstuvwxyz')
    letters_in_string = set(frequencies.keys())
    
    print("\nSummary:")
    print(f"Total strings entered: {len(all_strings)}")
    print(f"Total letters ignored (non-letters): {ignored_count}")
    if all_letters.issubset(letters_in_string):
        print("The combined input contains ALL letters of the alphabet ✅")
    else:
        missing = sorted(all_letters - letters_in_string)
        print(f"The combined input does NOT contain all letters ❌")
        print(f"Missing letters: {' '.join(missing)}")

interactive_letter_summary()