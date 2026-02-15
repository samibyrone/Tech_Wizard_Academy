total = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print("Total is:", total)




number = int(input("Enter a number (-1 to stop): "))

while number != -1:
    print("You entered:", number)
    number = int(input("Enter a number (-1 to stop): "))

print("Program ended.")




name = input("Enter a name (type 'stop' to end): ")

while name != "stop":
    print("Hello", name)
    name = input("Enter a name (type 'stop' to end): ")

print("Goodbye!")

