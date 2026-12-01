x = int(input())

p, q = (x + 11 - 1) // 11, (x + 11 - 1) % 11
if q < 6:
    ans = p * 2 - 1
else:
    ans = p * 2

print(ans)
