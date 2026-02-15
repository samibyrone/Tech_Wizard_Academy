n = int(input("Enter the number of rows: "))

print("(a) (b) (c) (d)")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("*", end="")
    print(" ", end="")

    for j in range(n, i - 1, -1):
        print("*", end="")
    
    print(" ", end="")
    for j in range(n, i - 1, -1):
        print("*", end="")
    
    print(" ", end="")
    for j in range(1, i + 1):
        print("*", end="")
    print()
print()
print()
print()



# ==========================================
# MINI PROJECT: Four-Way Pattern Generator
# ==========================================

print("FOUR-WAY STAR PATTERN GENERATOR")
print("--------------------------------")

n = int(input("Enter number of rows: "))

print("\n(a) (b) (c) (d)\n")

for row in range(1, n + 1):

    for col in range(1, n + 1):
        if col <= row:
            print("*", end="")
        else:
            print(" ", end="")

    print("   ", end="")

    for col in range(1, n + 1):
        if col >= row:
            print("*", end="")
        else:
            print(" ", end="")

    print("   ", end="")

    for col in range(1, n + 1):
        if col <= n - row + 1:
            print("*", end="")
        else:
            print(" ", end="")

    print("   ", end="")

    for col in range(1, n + 1):
        if col > n - row:
            print("*", end="")
        else:
            print(" ", end="")

    print()  # Move to next row

print("\nPattern generation complete!")
