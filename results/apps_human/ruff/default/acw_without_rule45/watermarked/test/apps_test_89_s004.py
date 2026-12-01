n = int(input())
ans = 0
ans += (n // 2) * (n // 2 + 1) if (n % 2 == 0) else ((1 + n) // 2) ** 2
print(ans)
