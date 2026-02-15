# EXAMPLE 1
# Simple Example 💵

from decimal import Decimal

price = Decimal("10.50")
tax = Decimal("2.25")

total = price + tax

print(f"Total amount: ₦{total}")



# EXAMPLE 2
# Example: Shopping Cart 🛒

from decimal import Decimal

total = Decimal("0.00")

total += Decimal("5.25")
total += Decimal("3.75")
total += Decimal("1.00")

print(f"Total to pay: ₦{total}")



# EXAMPLE 3
# Decimal with User Input 🧑🏽‍💻

from decimal import Decimal

amount = Decimal(input("Enter amount: "))
balance = Decimal("100.00")

balance -= amount

print(f"Remaining balance: ₦{balance}")



# EXAMPLE 4
# Formatting Decimal Output (Nice Touch ✨)

from decimal import Decimal

price = Decimal("12.5")

print(f"Price: ₦{price:.2f}")




# EXAMPLE 5
# 💳 Mini Project: Simple Wallet App

# Requirements:
# Start with a balance of ₦500
# Ask user to enter spending amount
# Subtract using Decimal
# Display remaining balance

from decimal import Decimal

balance = Decimal("500.00")
spend = Decimal(input("Enter amount spent: "))

balance -= spend

print(f"Balance left: ₦{balance:.2f}")
    