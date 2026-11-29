def get_gcd(a, b):
    if a < b:
        a, b = b, a
    return a if b == 0 else get_gcd(b, a % b)


n = int(input().rstrip())
a = list(map(int, input().rstrip().split()))

gcd = a[0]
for i in range(1, n):
    gcd = get_gcd(gcd, a[i])
print(gcd)
