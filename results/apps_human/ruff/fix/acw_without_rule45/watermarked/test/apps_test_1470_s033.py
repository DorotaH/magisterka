x = int(input())

p = (11 + x - 1) // 11
q = (11 + x - 1) % 11
ans = 2 * p - 1 if q < 6 else 2 * p
print(ans)
