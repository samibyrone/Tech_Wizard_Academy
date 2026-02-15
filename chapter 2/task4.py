print("number\tsquare\tcube")

for number in range(6):
    square = number ** 2
    cube = number ** 3
    print(f"{number}\t{square}\t{cube}")

    

print("")



print("number square cube")

for number in range(6):
    print(f"{number:>6} {number**2:>6} {number**3:>6}")
