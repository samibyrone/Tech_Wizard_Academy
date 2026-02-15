# Brute-force search for Pythagorean triples with sides <= 20
# Loop over all possible values for side1

for side1 in range(1, 21):
    for side2 in range(side1, 21):
        for hypotenuse in range(side2, 21): 
            if side1**2 + side2**2 == hypotenuse**2:
                print(f"Pythagorean triple: ({side1}, {side2}, {hypotenuse})")
print()
print()
print()

print("=== Pythagorean Triples Explorer ===")

min_value = int(input("Enter minimum side length: "))
max_value = int(input("Enter maximum side length: "))

if min_value < 1 or max_value < min_value:
    print("Invalid input! Ensure 1 <= min <= max.")
else:
    triples = [] 

    for side1 in range(min_value, max_value + 1):
        for side2 in range(side1, max_value + 1):
            for hypotenuse in range(side2, max_value + 1):
                if side1**2 + side2**2 == hypotenuse**2:
                    triples.append((side1, side2, hypotenuse))

    if triples:
        print(f"\nFound {len(triples)} Pythagorean triple(s):")
        for t in triples:
            print(f"  {t[0]}, {t[1]}, {t[2]}")
        
        largest_hypotenuse = max(triples, key=lambda x: x[2])
        print(f"\nTriple with the largest hypotenuse: {largest_hypotenuse}")
    else:
        print("No Pythagorean triples found in this range.")
print()
print() 
print()
print()



# =========================================
# Pythagorean Triples Explorer - Mini Project
# =========================================

import matplotlib.pyplot as plt

def find_pythagorean_triples(min_value, max_value):
    """
    Finds all Pythagorean triples where each side is
    between min_value and max_value (inclusive).
    Returns a list of triples.
    """
    triples = []
    for side1 in range(min_value, max_value + 1):
        for side2 in range(side1, max_value + 1):
            for hypotenuse in range(side2, max_value + 1):
                if side1**2 + side2**2 == hypotenuse**2:
                    triples.append((side1, side2, hypotenuse))
    return triples

def display_triples(triples):
    """Prints all found triples neatly."""
    if triples:
        print(f"\nFound {len(triples)} Pythagorean triple(s):")
        for t in triples:
            print(f"  {t[0]}, {t[1]}, {t[2]}")
    else:
        print("No Pythagorean triples found in this range.")

def plot_triples(triples):
    """Plots the right triangles using matplotlib."""
    for t in triples:
        side1, side2, hypotenuse = t
        plt.plot([0, side1], [0, 0], 'b') 
        plt.plot([0, 0], [0, side2], 'g') 
        plt.plot([0, side1], [side2, 0], 'r') 

    plt.title("Pythagorean Triples Visualization")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.grid(True)
    plt.show()

def main():
    print("=== Pythagorean Triples Explorer ===")
    
    min_value = int(input("Enter minimum side length: "))
    max_value = int(input("Enter maximum side length: "))
    
    if min_value < 1 or max_value < min_value:
        print("Invalid input! Ensure 1 <= min <= max.")
        return
    
    triples = find_pythagorean_triples(min_value, max_value)
    display_triples(triples)
    
    if triples:
        largest_hypotenuse = max(triples, key=lambda x: x[2])
        print(f"\nTriple with the largest hypotenuse: {largest_hypotenuse}")
    
    plot_choice = input("Do you want to visualize these triangles? (y/n): ").lower()
    if plot_choice == 'y' and triples:
        plot_triples(triples)

if __name__ == "__main__":
    main()
