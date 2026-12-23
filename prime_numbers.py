
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def generate_primes(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]


print("MATHEMATICAL PLAYGROUND")
print("-----------------------")

limit = 100

primes = generate_primes(limit)

print(f"Prime numbers up to {limit}:")
print(primes)

print(f"\nTotal primes found: {len(primes)}")
