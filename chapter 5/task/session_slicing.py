def slicing_practice():
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    half = len(alphabet) // 2
    
    print("a)", alphabet[0:half])
    print("b)", alphabet[:half])
    print("c)", alphabet[half:len(alphabet)])
    print("d)", alphabet[half:])
    print("e)", alphabet[::2])
    print("f)", alphabet[::-1])
    print("g)", alphabet[::-3])

slicing_practice()


print()
print()


text = "abcdefghijklmnopqrstuvwxyz"

def slicing_mini_project(text):
    length = len(text)
    half = length // 2
    
    print("Original:", text)
    
    print("First half:", text[:half])
    print("Second half:", text[half:])
    
    print("Every second letter:", text[::2])
    print("Every third letter:", text[::3])
    print("Reversed:", text[::-1])
    print("Reverse skipping 2:", text[::-2])
    
    if length % 2 == 0:
        print("Middle characters:", text[half-1:half+1])
    else:
        print("Middle character:", text[half])
    print("Without first & last:", text[1:-1])
    print("Every second (start at 1):", text[1::2])

slicing_mini_project(text)