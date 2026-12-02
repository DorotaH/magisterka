def bachgold(n):
    if n <= 2:
        return n, [n]
    if n % 2 == 0:
        return n // 2, (n // 2) * [2]
    return (n - 3) // 2, ((n - 3) // 2) * [2] + [3]


# Read input
n = int(input().strip())

# Get the result
k, primes = bachgold(n)

# Print the result
print(k)
print(' '.join(map(str, primes)))
