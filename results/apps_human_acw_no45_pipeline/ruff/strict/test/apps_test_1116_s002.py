def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


n = int(input())
for _ in range(n):
    r, b, k = list(map(int, input().split()))
    if r < b:
        r, b = b, r
    r, b = r // gcd(r, b), b // gcd(r, b)
    if (r + b - 2) // b >= k:
        print("REBEL")
    else:
        print("OBEY")
