n = int(input())
ans = 0
while (0 < n):
    if n % 8 == 1:
        ans += 1
    n //= 8
print(ans)
