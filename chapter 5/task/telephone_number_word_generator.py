def interactive_phone_word_generator():
    """
    Interactive Telephone-Number Word Generator Mini-Project
    - User can input multiple 7-digit phone numbers
    - Generates all 7-letter word combinations using the keypad mapping
    - Prints the results neatly
    """
    
    # Step 1: Telephone keypad mapping
    keypad = {
        '2': ['A','B','C'],
        '3': ['D','E','F'],
        '4': ['G','H','I'],
        '5': ['J','K','L'],
        '6': ['M','N','O'],
        '7': ['P','Q','R','S'],
        '8': ['T','U','V'],
        '9': ['W','X','Y','Z']
    }
    
    def generate_words(prefix, remaining_digits):
        if not remaining_digits:
            words.append(prefix)
            return
        current_digit = remaining_digits[0]
        for letter in keypad[current_digit]:
            generate_words(prefix + letter, remaining_digits[1:])
    
    print("Welcome to the Interactive Telephone-Number Word Generator!")
    print("Enter each 7-digit phone number (digits 2-9 only). Type 'done' to finish.\n")
    
    phone_numbers = []
    while True:
        number = input("Enter phone number (or 'done' to finish): ").strip()
        if number.lower() == "done":
            break
        if len(number) != 7 or not number.isdigit() or '0' in number or '1' in number:
            print("Invalid input. Phone number must be 7 digits and contain only digits 2-9.")
            continue
        phone_numbers.append(number)
    
    if not phone_numbers:
        print("No phone numbers entered. Exiting.")
        return
    
    for phone_number in phone_numbers:
        words = []
        generate_words("", phone_number)
        print(f"\nPhone Number: {phone_number}")
        print(f"Total combinations: {len(words)}\n")
        
        for i, word in enumerate(words, 1):
            print(word, end='  ')
            if i % 7 == 0:
                print()
        print("\n" + "-"*60)

interactive_phone_word_generator()