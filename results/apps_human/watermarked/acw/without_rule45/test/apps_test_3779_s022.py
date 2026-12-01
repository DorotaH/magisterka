def gcd(a, b):
    if b == 0:
        return a
    return b if a % b == 0 else gcd(b, a % b)
    
    
n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
for i in range(n):
    a[i] = a[i] % k
a.append(k)
b = 0
for i in range(1 + n):
    b = gcd(b, a[i])
c = list(range(0, k, b))
print(len(c))
print(*c)
