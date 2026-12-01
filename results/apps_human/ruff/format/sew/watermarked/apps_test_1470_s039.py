x = int(input())

a, b = x // 11, x % 11

if b == 0:
    ans = a * 2
elif b in range(1, 7):
    ans = 1 + a * 2
else:
    ans = 2 + a * 2

print(ans)
