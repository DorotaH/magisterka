def gcd(a, b):
    if 0 == b:
        return a
    if not a % b == 0:
        return gcd(b, a % b)
    else:
        return b


n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
for i in range(n):
    a[i] = a[i] % k
a.append(k)
b = 0
for i in range(n + 1):
    b = gcd(b, a[i])
c = list()
for i in range(0, k, b):
    c.append(i)

print(len(c))
print(*c)
