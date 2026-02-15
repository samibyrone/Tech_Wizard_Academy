def fahrenheit(celsius):
    return (9 / 5) * celsius + 32

def convert_single_temperature():
    celsius = float(input("Enter temperature in Celsius: "))
    f = fahrenheit(celsius)
    print(f"{celsius}°C = {f:.1f}°F")

def temperature_table(start, end):
    print("\nCelsius (°C)   Fahrenheit (°F)")
    print("-------------------------------")

    for c in range(start, end + 1):
        f = fahrenheit(c)
        print(f"{c:>10}   {f:>14.1f}")


def main():
    while True:
        print("\n--- Temperature Conversion in Celsius  ---")
        print("1. Convert a single Celsius temperature")
        print("2. Display Celsius → Fahrenheit table")
        print("3. Exit")
        print()

        choice = input("Choose an option (1–3): ")
        print()

        if choice == "1":
            convert_single_temperature()
        elif choice == "2":
            start = int(input("Enter start Celsius value: "))
            end = int(input("Enter end Celsius value: "))
            temperature_table(start, end)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()




print()
print()
print()



# 🌡 Mini Project: Temperature Conversion Extended
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (9 / 5) * celsius + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (5 / 9) * (fahrenheit - 32)

def convert_single_temperature():
    """Convert a single temperature based on your choice"""
    while True:
        choice = input("Convert from (C)elsius or (F)ahrenheit? ").strip().upper()
        if choice not in ("C", "F"):
            print("Invalid choice. Enter 'C' or 'F'.")
            continue

        try:
            temp = float(input("Enter temperature: "))
        except ValueError:
            print("Invalid input. Enter a number.")
            continue

        if choice == "C":
            print(f"{temp:.1f}°C = {celsius_to_fahrenheit(temp):.1f}°F")
        else:
            print(f"{temp:.1f}°F = {fahrenheit_to_celsius(temp):.1f}°C")
        break

def temperature_table():
    """Generate a temperature table with decimal steps"""
    while True:
        try:
            start = float(input("Start temperature: "))
            end = float(input("End temperature: "))
            step = float(input("Step size (e.g., 0.5): "))
            if step <= 0:
                print("Step size must be positive.")
                continue
        except ValueError:
            print("Invalid input. Enter numbers only.")
            continue
        break

    print("\nCelsius (°C)   Fahrenheit (°F)")
    print("-------------------------------")
    temp = start
    while temp <= end + 1e-9:  # tiny epsilon to avoid floating point issues
        print(f"{temp:>10.1f}   {celsius_to_fahrenheit(temp):>14.1f}")
        temp += step

def main():
    while True:
        print("\n--- Temperature Conversion Mini Project ---")
        print("1. Convert a single temperature")
        print("2. Display Celsius → Fahrenheit table")
        print("3. Exit")

        choice = input("Choose an option (1–3): ")
        if choice == "1":
            convert_single_temperature()
        elif choice == "2":
            temperature_table()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
main()
