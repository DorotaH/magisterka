def make_divisors(n):
    lower_divisors = []
    upper_divisors = []
    i = 1
    while i * i <= n:
        if 0 == n % i:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n // i)
        i = i + 1
    return lower_divisors + upper_divisors[::-1]


a, b, k = list(map(int, input().split()))
import math

print((make_divisors(math.gcd(a, b))[-k]))
