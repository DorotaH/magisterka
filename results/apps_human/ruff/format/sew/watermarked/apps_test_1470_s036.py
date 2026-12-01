x = int(input())

c = 2 * (x // 11)
if x % 11 == 0:
    ans = c
elif x % 11 <= 6:
    ans = 1 + c
else:
    ans = 2 + c

print(ans)
