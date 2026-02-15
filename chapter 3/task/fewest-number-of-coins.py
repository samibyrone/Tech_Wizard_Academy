price = float(input("Enter purchase price (≤ $1.00): "))

change = round((1.00 - price) * 100)

quarters = change // 25
change = change % 25

dimes = change // 10
change = change % 10

nickels = change // 5
change = change % 5

pennies = change

print("Your change is:")
print()
print(quarters, "quarters")
print()
print(dimes, "dimes")
print()
print(nickels, "nickels")
print()
print(pennies, "pennies")
print()


