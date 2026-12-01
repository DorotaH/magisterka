n, ans = int(input()), 0
if n % 3 == 0:
    ans += (n // 3) * 2
elif 1 == n % 3:
    ans += 1 + (n // 3) * 2
elif 2 == n % 3:
    ans += 1 + (n // 3) * 2
print(ans)
