# Using a loop

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Error: Number must be non-negative.")
else:
    factorial = 1
    for i in range(1, number + 1):
        factorial *= i

    print(f"The factorial of {number} is {factorial}")

print("")
print("")


# Using Recursion

def factorial(num):
    if num == 0:
        return 1
    else:
        return num * factorial(num-1)   
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Error: Number must be non-negative.")
else:
    print(f"The factorial of {number} is {factorial(number)}")
print("")




# 🔢 Mini Project: Factorial Explorer & Probability Calculator
# 🎯 Project Objective

# Students will create a Python program that:
# Computes factorials for any non-negative integer.
# Explores very large numbers and understands rapid growth of factorials.
# Compares loop-based vs recursion-based factorial performance.
# Applies factorials to solve probability/combinatorics problems (e.g., combinations).

import time

# --- Loop-based factorial ---
def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# --- Recursive factorial ---
def factorial_recursive(n):
    if n == 0:
        return 1
    return n * factorial_recursive(n-1)

# --- Combination function using factorial ---
def combination(n, k, factorial_func):
    return factorial_func(n) // (factorial_func(k) * factorial_func(n - k))

# --- Main Program ---
n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Error: Number must be non-negative.")
else:
    # Loop factorial
    start_time = time.time()
    fact_loop = factorial_loop(n)
    loop_time = time.time() - start_time

    # Recursive factorial
    start_time = time.time()
    fact_rec = factorial_recursive(n)
    rec_time = time.time() - start_time

    print(f"\nFactorial of {n} (Loop): {fact_loop}")
    print(f"Factorial of {n} (Recursion): {fact_rec}")
    print(f"Loop execution time: {loop_time:.6f} seconds")
    print(f"Recursion execution time: {rec_time:.6f} seconds")

    # Large number scientific notation
    print(f"Factorial in scientific notation: {fact_loop:.5e}")

    # Probability / Combinations
    k = int(input("\nEnter k to calculate C(n, k): "))
    if k < 0 or k > n:
        print("Invalid k value")
    else:
        comb = combination(n, k, factorial_loop)
        print(f"C({n}, {k}) = {comb}")
