x = int(input())

p = (11 + x - 1) // 11
q = (11 + x - 1) % 11
ans = 2 * p - 1 if 6 > q else 2 * p
print(ans)
