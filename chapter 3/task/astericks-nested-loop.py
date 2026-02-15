for i in range(5):
    for j in range(5):
        print('*', end='')
    print()
print()

# Pattern 1: Right-angled triangle
for i in range(1, 6):
    for j in range(i):
        print('*', end='')
    print()
print()

# Pattern 2: Inverted right-angled triangle
for i in range(5, 0, -1):
    for j in range(i):
        print('*', end='')
    print()
print()

# Pattern 3: Right-aligned triangle
for i in range(1, 6):
    for j in range(5 - i):
        print(' ', end='')
    for j in range(i):
        print('*', end='')
    print()
print()

# Pattern 5: Pyramid
rows = 5
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(' ', end='')
    for j in range(2 * i - 1):
        print('*', end='')
    print()
print("")
print("")
print("")



# Mini Project: Custom Pattern Generator
# Collecting user input
symbol = input("Enter a symbol (e.g., *, #, 5, A): ")
rows = int(input("Enter the number of rows: "))

# Pattern 1: Square
print("\nPattern 1: Square")
for i in range(rows):
    for j in range(rows):
        print(symbol, end='')
    print()
print()

# Pattern 2: Right-angled triangle
print("Pattern 2: Right-angled triangle")
for i in range(1, rows + 1):
    for j in range(i):
        print(symbol, end='')
    print()
print()

# Pattern 3: Inverted right-angled triangle
print("Pattern 3: Inverted triangle")
for i in range(rows, 0, -1):
    for j in range(i):
        print(symbol, end='')
    print()
print()

# Pattern 4: Right-aligned triangle
print("Pattern 4: Right-aligned triangle")
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(' ', end='') 
    for j in range(i):
        print(symbol, end='')
    print()
print()

# Pattern 5: Inverted right-aligned triangle (fixed)
print("Pattern 5: Inverted right-aligned triangle")
for i in range(rows, 0, -1):
    for j in range(rows - i):
        print(' ', end='') 
    for j in range(i):
        print(symbol, end='')
    print()
print()

# Pattern 6: Pyramid
print("Pattern 6: Pyramid")
for i in range(1, rows + 1):
    for j in range(rows - i):
        print(' ', end='')
    for j in range(2 * i - 1):
        print(symbol, end='')
    print()
print()
print()
print()



# Mini Project: Horizontal Pattern Printer with loop
# Collect user input
symbol = input("Enter a symbol (e.g., *, #, 5, A): ")
rows = int(input("Enter the number of rows: "))

print("\nAll patterns printed in a single line, row by row:\n")

for i in range(1, rows + 1):
    # Pattern 1: Square (rows full of symbols)
    print(symbol * rows, end='  ')

    # Pattern 2: Right-angled triangle
    print(symbol * i, end='  ')

    # Pattern 3: Inverted right-angled triangle
    print(symbol * (rows - i + 1), end='  ')

    # Pattern 4: Right-aligned triangle
    print(' ' * (rows - i) + symbol * i, end='  ')

    # Pattern 5: Inverted right-aligned triangle
    print(' ' * (i - 1) + symbol * (rows - i + 1), end='  ')

    # Pattern 6: Pyramid
    print(' ' * (rows - i) + symbol * (2 * i - 1), end='  ')
    print()
