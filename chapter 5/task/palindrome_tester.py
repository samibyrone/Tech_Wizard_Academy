def interactive_palindrome_tester():
    """
    Interactive Palindrome Tester:
    - User can input multiple strings
    - Only letters are considered
    - Ignores case, numbers, punctuation
    - Prints cleaned reversed string, palindrome check, ignored characters
    """
    print("Welcome to the Interactive Palindrome Tester!")
    print("Enter each string and press Enter. Type 'done' when finished.\n")
    
    user_strings = []
    while True:
        s = input("Enter a string (or 'done' to finish): ")
        if s.lower() == "done":
            break
        if s.strip() == "":
            print("Please enter a non-empty string.")
            continue
        user_strings.append(s)
    
    if not user_strings:
        print("No strings entered. Exiting.")
        return
    
    print("\nResults:\n")
    print(f"{'Original':^30} | {'Cleaned & Reversed':^20} | {'Palindrome?':^12} | {'Ignored':^7}")
    print("-"*80)
    
    total_palindromes = 0
    
    for s in user_strings:
        cleaned = ""
        ignored_count = 0
        
        for char in s:
            if char.isalpha():
                cleaned += char.lower()
            else:
                ignored_count += 1
        stack = list(cleaned)
        is_palindrome_flag = True
        for char in cleaned:
            if char != stack.pop():
                is_palindrome_flag = False
                break
        
        reversed_cleaned = cleaned[::-1]
        
        if is_palindrome_flag:
            total_palindromes += 1
        
        print(f"{s:<30} | {reversed_cleaned:<20} | {str(is_palindrome_flag):^12} | {ignored_count:^7}")
    
    print("\nSummary:")
    print(f"Total strings entered: {len(user_strings)}")
    print(f"Total palindromes found: {total_palindromes}")

if __name__ == "__main__":
    interactive_palindrome_tester()
