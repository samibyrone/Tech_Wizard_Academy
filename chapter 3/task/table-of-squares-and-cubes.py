print(f"{'number':>6} {'square':>6} {'cube':>6}")

for number in range(6):
    square = number ** 2
    cube = number ** 3
    print(f"{number:>6} {square:>6} {cube:>6}")

print("")
print("")
print("")



# Full Mini Project Code

print("SMART MATH TABLE\n")

print(f"{'Number':>6} {'Square':>6} {'Cube':>6} {'Type':>6}")

for number in range(1, 11):
    square = number ** 2
    cube = number ** 3

    if number % 2 == 0:
        kind = "Even"
    else:
        kind = "Odd"

    print(f"{number:>6} {square:>6} {cube:>6} {kind:>6}")
