principal = 12000000  
rate = 0.07

print(f"{'Year':>4} {'Amount':>12}")

for year in range(1, 31):
    amount = principal * (1 + rate) ** year
    print(f"{year:>4} {amount:>12.2f}")

print("")
print("")



# 💰 Mini Finance Project
# 📈 Investment Growth Simulator

principal = float(input("Enter starting amount: "))
rate = float(input("Enter annual interest rate (e.g. 7 for 7%): ")) / 100
years = int(input("Enter number of years: "))

amounts = []
current_amount = principal
double_year = None

print("\nYearly Investment Growth")
print(f"{'Year':>4} {'Amount':>12}")

for year in range(1, years + 1):
    current_amount = current_amount * (1 + rate)
    amounts.append(current_amount)

    print(f"{year:>4} {current_amount:>12.2f}")

    if double_year is None and current_amount >= principal * 2:
        double_year = year

profit = current_amount - principal
print("\nTotal profit:", f"{profit:.2f}")

if double_year:
    print("Your investment doubled in year:", double_year)
else:
    print("Your investment did not double within the given years.")
