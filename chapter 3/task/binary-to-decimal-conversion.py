# =====================================
# MINI PROJECT: Binary to Decimal
# =====================================

binary = int(input("Enter a binary number (0s and 1s only): "))

decimal = 0
power = 1  # represents 2^0 initially

while binary > 0:
    digit = binary % 10
    decimal = decimal + digit * power
    power = power * 2
    binary = binary // 10

print("Decimal equivalent:", decimal)
print()
print()
print()