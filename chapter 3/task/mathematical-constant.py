import math

approx_pi = 0.0
sign = 1
denominator = 1
terms = 0

print(f"{' Terms ':>5}   {' π Approximation ':>15}")
print(" - " * 22)

while terms < 10000:
    approx_pi += sign * (4 / denominator)
    terms += 1

    if terms <= 10: 
        print(f"{terms:>5} {approx_pi:>15.10f}")

    if abs(approx_pi - math.pi) < 0.00001:
        break

    sign *= -1
    denominator += 2

print(f"\nπ reached 5 decimal places after {terms} terms")
