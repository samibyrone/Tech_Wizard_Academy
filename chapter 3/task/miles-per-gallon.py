total_miles = 0
total_gallons = 0

while True:
    gallons = float(input("Enter the gallons used (-1 to end): "))
    if gallons == -1:
        break

    miles = float(input("Enter the miles driven: "))

    mpg = miles / gallons
    print(f"The miles/gallon for this tank was {mpg:.6f}")
    print("")
    print("")

    total_miles += miles
    total_gallons += gallons

if total_gallons > 0:
    overall_mpg = total_miles / total_gallons
    print(f"The overall average miles/gallon was {overall_mpg:.6f}")
else:
    print("No data entered.")

print("")





# ⛽ Mini Project: MPG Tracker & Analyzer
# 🎯 Project Objective

# Create a Python program that:
# Tracks multiple tankfuls of fuel
# Calculates miles per gallon (MPG) for each tank
# Handles invalid input
# Finds the best and worst MPG
# Summarizes overall statistics
# (Advanced) Visualizes MPG over time using a plot


import matplotlib.pyplot as plt

mpg_list = []
tank_numbers = []
tank_count = 0

while True:
    gallons = float(input("Enter the gallons used for your trip (-1 to end): "))
    if gallons == -1:
        break
    if gallons <= 0:
        print("Gallons must be greater than 0. Try again.")
        continue

    miles = float(input("Enter miles driven on your trip: "))
    if miles < 0:
        print("Miles cannot be negative. Try again.")
        continue

    tank_count += 1
    tank_numbers.append(tank_count)
    mpg = miles / gallons
    mpg_list.append(mpg)

    print(f"The miles/gallon for tank {tank_count} was {mpg:.2f}")
    print("")
    print("")

# Summary Statistics
if mpg_list:
    overall_mpg = sum(mpg_list) / len(mpg_list)
    best_mpg = max(mpg_list)
    worst_mpg = min(mpg_list)
    best_tank = mpg_list.index(best_mpg) + 1
    worst_tank = mpg_list.index(worst_mpg) + 1

    print(f"\nOverall average MPG: {overall_mpg:.2f}")
    print(f"Best tank MPG: {best_mpg:.2f} (Tank {best_tank})")
    print(f"Worst tank MPG: {worst_mpg:.2f} (Tank {worst_tank})")

    # Advanced: Plot MPG per tank
    plt.plot(tank_numbers, mpg_list, marker='o', linestyle='-')
    plt.title("Miles per Gallon per Tank")
    plt.xlabel("Tank Number")
    plt.ylabel("MPG")
    plt.grid(True)
    plt.show()
else:
    print("No valid tank data entered.")
