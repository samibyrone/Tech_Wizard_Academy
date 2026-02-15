# World Population Growth Simulation

initial_population = 8_200_000_000
growth_rate = 0.009

population = initial_population
double_population = initial_population * 2
quadruple_population = initial_population * 4

double_year = None
quadruple_year = None

print(f"{'Year':<6}{'Population':<20}{'Increase'}")
print("-" * 45)

for year in range(1, 101):
    increase = population * growth_rate
    population += increase

    print(f"{year:<6}{int(population):<20}{int(increase)}")

    if double_year is None and population >= double_population:
        double_year = year

    if quadruple_year is None and population >= quadruple_population:
        quadruple_year = year

print("\nResults:")
print(f"Population doubles in year: {double_year}")
print(f"Population quadruples in year: {quadruple_year}")
print()
print()
print()



# ✅ COMPLETE MINI PROJECT CODE 
print("WORLD POPULATION GROWTH SIMULATOR")
print("--------------------------------")

population = float(input("Enter current world population (e.g. 8200000000): "))
growth_rate = float(input("Enter annual growth rate (e.g. 0.9 for 0.9%): ")) / 100
years = int(input("Enter number of years to simulate: "))

initial_population = population
double_population = initial_population * 2
quadruple_population = initial_population * 4

double_year = None
quadruple_year = None

print("\nYear\tPopulation\t\tIncrease")
print("-----------------------------------------------")

for year in range(1, years + 1):
    increase = population * growth_rate
    population += increase

    print(f"{year}\t{int(population):,}\t\t{int(increase):,}")

    if double_year is None and population >= double_population:
        double_year = year

    if quadruple_year is None and population >= quadruple_population:
        quadruple_year = year

print("\nSUMMARY")
print("-------")

if double_year:
    print(f"The population doubles in year {double_year}.")
else:
    print("The population does not double within this period.")

if quadruple_year:
    print(f"The population quadruples in year {quadruple_year}.")
else:
    print("The population does not quadruple within this period.")
