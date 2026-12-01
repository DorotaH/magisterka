def gcd(a, b):
    return a if (b == 0) else gcd(b, a % b)


n, k = map(int, input().split())
l = 1
for _ in range(k):
    l *= 10
print(str(n // gcd(n, l)) + "0" * k)
