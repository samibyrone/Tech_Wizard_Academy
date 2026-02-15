def average(first, *args):
    total = first
    count = 1

    for value in args:
        total += value
        count += 1

    return total / count

numbers = input("Enter numbers separated by spaces: ").split()
numbers = [int(num) for num in numbers]

result = average(numbers[0], *numbers[1:])
print("Average:", result)


print()
print()



# Complete Mini Statistics Program (With Validation)
def statistics(first, *args):
    total = first
    minimum = first
    maximum = first
    count = 1

    for value in args:
        total += value
        count += 1

        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value

    average = total / count

    print("\nResults:")
    print("Sum:", total)
    print("Average:", average)
    print("Minimum:", minimum)
    print("Maximum:", maximum)


# Input validation loop
while True:
    user_input = input("Enter numbers separated by spaces: ").strip()

    if not user_input:
        print("Input cannot be empty. Please enter at least one number.")
        continue

    try:
        numbers = [float(num) for num in user_input.split()]
        break
    except ValueError:
        print("Invalid input. Please enter only numbers.")

# Call function
statistics(numbers[0], *numbers[1:])
