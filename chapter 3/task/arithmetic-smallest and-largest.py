numbers = []

for i in range(4):
    num = int(input(f"Enter integer {i + 1}: "))
    numbers.append(num)

total = sum(numbers)
average = total / len(numbers)

product = 1
for num in numbers:
    product *= num

smallest = min(numbers)
largest = max(numbers)

print("\nResults:")
print("Sum:", total)
print("Average:", average)
print("Product:", product)
print("Smallest:", smallest)
print("Largest:", largest)
