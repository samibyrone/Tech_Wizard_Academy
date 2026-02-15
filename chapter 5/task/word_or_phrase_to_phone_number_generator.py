def word_to_phone_number():
    """
    Convert a 7-letter word or phrase to a phone number (vanity number).
    Ignores spaces and punctuation, only letters are mapped.
    """
    
    letter_to_digit = {
        'A': '2', 'B': '2', 'C': '2',
        'D': '3', 'E': '3', 'F': '3',
        'G': '4', 'H': '4', 'I': '4',
        'J': '5', 'K': '5', 'L': '5',
        'M': '6', 'N': '6', 'O': '6',
        'P': '7', 'Q': '7', 'R': '7', 'S': '7',
        'T': '8', 'U': '8', 'V': '8',
        'W': '9', 'X': '9', 'Y': '9', 'Z': '9'
    }
    
    user_input = input("Enter a 7-letter word or phrase (letters only): ").upper().strip()
    
    cleaned_input = ""
    for char in user_input:
        if char.isalpha():
            cleaned_input += char
    
    if len(cleaned_input) != 7:
        print("Error: Please enter exactly 7 letters (letters only).")
        return
    
    phone_number = ""
    for char in cleaned_input:
        phone_number += letter_to_digit[char]
    
    formatted_number = f"{phone_number[:3]}-{phone_number[3:]}"
    print(f"\nThe phone number corresponding to '{cleaned_input}' is: {formatted_number}")

word_to_phone_number()