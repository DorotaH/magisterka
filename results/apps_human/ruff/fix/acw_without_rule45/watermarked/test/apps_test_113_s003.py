def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


n, k = list(map(int, input().split()))
print(10 ** k * n // gcd(n, 10**k))
