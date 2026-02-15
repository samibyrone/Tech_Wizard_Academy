def sieve_of_eratosthenes(limit):
    """
    Find all prime numbers less than `limit` using the Sieve of Eratosthenes.
    Prints all primes found.
    """
    primes = [True] * limit
    
    primes[0] = primes[1] = False
    
    for current in range(2, int(limit ** 0.5) + 1):
        if primes[current]:
            for multiple in range(current*current, limit, current):
                primes[multiple] = False    
    
    prime_numbers = [index for index, is_prime in enumerate(primes) if is_prime]
    
    print(f"Prime numbers less than {limit}:")
    print(prime_numbers)
sieve_of_eratosthenes(1000)


print()
print()
print()


# ✅ Function Implementation
def sieve_of_eratosthenes(limit):
    """
    Find all prime numbers less than `limit` using the Sieve of Eratosthenes.
    Prints the primes 10 per line and returns the count of primes.
    Optimized for large ranges.
    """
    if limit < 2:
        print("No primes less than 2.")
        return 0
    
    primes = [True] * limit
    primes[0] = primes[1] = False 
    
    for current in range(2, int(limit ** 0.5) + 1):
        if primes[current]:
            for multiple in range(current*current, limit, current):
                primes[multiple] = False
    
    prime_numbers = [i for i, is_prime in enumerate(primes) if is_prime]
    
    print(f"\nPrime numbers less than {limit} (10 per line):\n")
    for i in range(0, len(prime_numbers), 10):
        print(", ".join(str(n) for n in prime_numbers[i:i+10]))
    
    return len(prime_numbers)

try:
    user_limit = int(input("Enter the limit to find primes: "))
    count = sieve_of_eratosthenes(user_limit)
    print(f"\nTotal number of primes less than {user_limit}: {count}")
except ValueError:
    print("Please enter a valid integer.")
