# Example: Stopping Early

for number in range(1, 10):
    if number == 5:
        break
    print(number)


# EXAMPLE 2
# The continue Statement 
# Skip a Number

for number in range(1, 6):
    if number == 3:
        continue
    print(number)



# EXAMPLE 3
# Using break with a Sentinel-Controlled Loop 🛑

while True:
    number = int(input("Enter a number (-1 to stop): "))
    if number == -1:
        break
    print("You entered:", number)

# 📌 Loop stops immediately when user enters -1.




# EXAMPLE 4
# Using continue in a Loop 🔄

for i in range(1, 6):
    if i % 2 == 0:
        continue 
    print(i)

# 📌 Only odd numbers are printed.





# 🎮 Mini Project: Candy Collector

# Requirements:
# Loop asking user for candy color
# Skip “red” candies using continue
# Stop asking if user types “stop” using break
# Count the candies collected

count = 0

while True:
    candy = input("Enter candy color (or 'stop'): ")
    if candy == "stop":
        break
    if candy == "red":
        continue
    count += 1

print("Candies collected:", count)
