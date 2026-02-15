for i in range(2):
    value = int(input('Enter an integer (-1 to break): '))
    print('You entered:', value)

    if value == -1:
        break
else:
    print('The loop terminated without executing the break')
print()
print()
print()



students = ["John", "Mary", "Sam", "Lisa"]

name = input("Enter student name to search: ")

for student in students:
    if student == name:
        print("Student found!")
        break
else:
    print("Student not found.")
print()
print()
print()


# Linear Search WITHOUT for–else
numbers = [4, 7, 2, 9, 1]
target = int(input("Enter number to search: "))

found = False

for num in numbers:
    if num == target:
        found = True
        break

if found:
    print("Number found")
else:
    print("Number not found")
print()
print()
print()


# Another Real-World Example: Password Checking
passwords = ["1234", "admin", "guest"]

user_input = input("Enter password: ")

for pwd in passwords:
    if pwd == user_input:
        print("Access granted")
        break
else:
    print("Access denied")
