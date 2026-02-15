num1 = int(input("Enter first integer: "))
num2 = int(input("Enter second integer: "))
num3 = int(input("Enter third integer: "))


total_sum = num1 + num2 + num3
average = total_sum / 3
product = num1 * num2 * num3
smallest = min(num1, num2, num3)
largest = max(num1, num2, num3)


print("\nResults:")
print("Sum:", total_sum)
print("Average:", average)
print("Product:", product)
print("Smallest:", smallest)
print("Largest:", largest)



#PSUEDOCODE
# START

# INPUT first_number
# INPUT second_number
# INPUT third_number

# SET sum = first_number + second_number + third_number
# SET average = sum / 3
# SET product = first_number × second_number × third_number

# SET smallest = first_number
# IF second_number < smallest THEN  smallest = second_number
# END IF
#    IF third_number < smallest THEN   smallest = third_number


# SET largest = first_number
# IF second_number > largest THEN    largest = second_number
# END IF
# IF third_number > largest THEN    largest = third_number


# OUTPUT sum
# OUTPUT average
# OUTPUT product
# OUTPUT smallest
# OUTPUT largest
