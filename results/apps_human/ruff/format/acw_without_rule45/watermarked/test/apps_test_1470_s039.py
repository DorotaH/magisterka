x = int(input())

a = x // 11
b = x % 11

if b == 0:
    ans = 2 * a
elif b in range(1, 7):
    ans = 2 * a + 1
else:
    ans = 2 * a + 2

print(ans)
