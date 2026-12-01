n, ans = int(input()), 0
if not (n % 2 == 0):
    ans += ((n + 1) // 2) ** 2
else:
    ans += (n // 2) * (n // 2 + 1)

print(ans)
