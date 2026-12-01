n = int(input())
ans = 0
for a in range(1, 1 + n):
    for b in range(a, 1 + n):
        c = a ^ b
        if a + b > c >= b and n >= c:
            ans += 1
print(ans)
