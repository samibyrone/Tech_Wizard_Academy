number = int(input("Enter a five-digit integer: "))

divisor = 10000

while divisor > 0:
    digit = number // divisor
    print(digit, end=" ")

    number = number % divisor
    divisor = divisor // 10

print("")
print()



# example 2
# Print Digits on Separate Lines (Left to Right)

number = int(input("Enter a number: "))

temp = number
divisor = 1

while temp >= 10:
    temp //= 10
    divisor *= 10

while divisor > 0:
    digit = number // divisor
    print(digit)
    number %= divisor
    divisor //= 10

print("")



# example 3
# Reverse the Digits


number = int(input("Enter a number: "))
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("Reversed number:", reverse)

print("")



# example 4
# Count How Many Digits the Number Has 🔢

number = int(input("Enter a number: "))
count = 0

while number > 0:
    count += 1
    number //= 10

print("Number of digits:", count)
