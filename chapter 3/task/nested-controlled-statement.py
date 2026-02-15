largest = float('-inf')
second_largest = float('-inf')
third_largest = float('-inf')

for index in range(10):
    number = int(input(f"Enter number {index + 1}: "))

    if number > largest:
        third_largest = second_largest
        second_largest = largest
        largest = number
    elif number > second_largest:
        third_largest = second_largest
        second_largest = number
    elif number > third_largest:
        third_largest = number

print("\nThree largest values:")
print("")
print(f"Largest: {largest}")
print("")
print(f"Second Largest: {second_largest}")
print("")
print(f"Third Largest: {third_largest}")
print("")
print("")






numbers = []
for i in range(10):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)

largest = float('-inf')
second_largest = float('-inf')
third_largest = float('-inf')

for number in numbers:
    if number > largest:
        third_largest = second_largest
        second_largest = largest
        largest = number
    elif number > second_largest:
        third_largest = second_largest
        second_largest = number
    elif number > third_largest:
        third_largest = number

print("")
print("\nThree largest values:")
print("")
print(f"Largest: {largest}")
print("")
print(f"Second Largest: {second_largest}")
print("")
print(f"Third Largest: {third_largest}")
print("")
print("")



# Collect input using while loop
# Process numbers using while loop
numbers = []
count = 0

while count < 10:
    num = int(input(f"Enter number {count + 1}: "))
    numbers.append(num)
    count += 1

largest = float('-inf')
second_largest = float('-inf')
third_largest = float('-inf')

index = 0

while index < len(numbers):
    number = numbers[index]

    if number > largest:
        third_largest = second_largest
        second_largest = largest
        largest = number
    elif number > second_largest:
        third_largest = second_largest
        second_largest = number
    elif number > third_largest:
        third_largest = number

    index += 1

print("")
print("\nThree largest values:")
print("")
print(f"Largest: {largest}")
print("")
print(f"Second Largest: {second_largest}")
print("")
print(f"Third Largest: {third_largest}")
