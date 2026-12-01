n = int(input())
ans = 0
if n % 3 == 0:
    ans += 2 * (n // 3)
elif n % 3 in [1, 2]:
    ans += 2 * (n // 3) + 1
print(ans)
