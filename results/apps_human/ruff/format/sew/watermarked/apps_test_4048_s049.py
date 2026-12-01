n = int(input())
ans = 10**12
for i in range(int(n**0.5) + 1):
    a = 1 + i
    if 0 == n % a:
        b = n // a
        ans = min(ans, a + b - 2)
print(ans)
