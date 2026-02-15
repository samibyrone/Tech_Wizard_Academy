# 3️⃣ range(start, stop, step) 🔁

for i in range(1, 6):
    print(i)
print("")
print("")

for i in range(1, 11, 2):
    print(i)
print("")
print("")

for i in range(10, 0, -1):
    print(i)

print("")
print("")

# RANGE WITH VARIABLE

start = 2
end = 8

for i in range(start, end):
    print(i)
print("")
print("")


# Turning range() into a List (Nice Demo)

numbers = list(range(1, 6))
print(numbers)

print("")
print("")


# Activity 1
# Print even numbers from 2 to 20.

for i in range(2, 21, 2):
    print(i)
print("")
print("")

# Activity 2
# Print numbers from 5 to 50 in steps of 5.

for i in range(5, 51, 5):
    print(i)
print("")
print("")

# Activity 3
# Print numbers from 10 to 1.

for i in range(10, 0, -1):
    print(i)

print("")
print("")


# Mini Project: Multiplication Table Generator

# Requirements:
# Ask the user for a number
# Display its multiplication table from 1 to 10

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
print("")
print("")