factorial = 1
e_value = 0.0

print(f"{'Term': >4} {'e Approximation': >20}")
print("-" * 25)

for number in range(10):
    if number > 0:
        factorial *= number
    e_value += 1 / factorial
    print(f"{number + 1 : >4} {e_value: >20.10f}")
