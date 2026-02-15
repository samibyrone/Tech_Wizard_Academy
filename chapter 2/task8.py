num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))

smallest = middle = largest = 0

if num1 <= num2 and num1 <= num3:
    smallest = num1
    if num2 <= num3:
        middle = num2
        largest = num3
    else:
        middle = num3
        largest = num2
elif num2 <= num1 and num2 <= num3:
    smallest = num2
    if num1 <= num3:
        middle = num1
        largest = num3
    else:
        middle = num3
        largest = num1
else:
    smallest = num3
    if num1 <= num2:
        middle = num1
        largest = num2
    else:
        middle = num2
        largest = num1

print("Numbers in ascending order:", smallest," ", middle," ", largest)


# PSUEDOCODE
# START

# INPUT number1
# INPUT number2
# INPUT number3

# IF number1 <= number2 AND number1 <= number3 THEN
#     smallest = number1
#     IF number2 <= number3 THEN
#         middle = number2
#         largest = number3
#     ELSE
#         middle = number3
#         largest = number2
#     
# ELSE IF number2 <= number1 AND number2 <= number3 THEN
#     smallest = number2
#     IF number1 <= number3 THEN
#         middle = number1
#         largest = number3
#     ELSE
#         middle = number3
#         largest = number1
#     
# ELSE
#     smallest = number3
#     IF number1 <= number2 THEN
#         middle = number1
#         largest = number2
#     ELSE
#         middle = number2
#         largest = number1
#     
# END IF

# OUTPUT smallest, middle, largest

# END
