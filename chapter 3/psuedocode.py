# START
#  Ask user for name
#  Display greeting
# END

name = input("Enter your name: ")
print("Hello", name)

print("")


# START
# Repeat from 1 to 5
# Display number
# END

for number in range(1, 6):
    print(number)

print("")


# START
# Set total to 0
# Ask for number
# While number is not -1
# Add number to total
# Ask for number again
# Display total
# END

total = 0
number = int(input("Enter a number (-1 to stop): "))

while number != -1:
    total += number
    number = int(input("Enter a number (-1 to stop): "))

print("Total:", total)

print("")


# START
# Ask for score
# If score >= 50
# Display Pass
# Else
# Display Fail
# END

score = int(input("Enter score: "))

if score >= 50:
    print("Pass")
else:
    print("Fail")

print("")

# START
# Ask for age
# If age >= 10
# Display "Welcome"
# Else
# Display "Too young"
# END

age = int(input("Enter your age: "))

if age >= 10:
    print("Welcome")
else:
    print("Too young")


print("")


# EXAMPLE
total = 0

for i in range(3):
    score = int(input("Enter score: "))
    total += score

average = total / 3

if average >= 50:
    print("Pass")
else:
    print("Fail")
