def  gcd(a, b):
    if not b == 0:
        return gcd(b, a % b)
    else:
        return a

n, k = list(map(int, input().split()))
print(n // gcd(n, 10**k) * (10 ** k))
