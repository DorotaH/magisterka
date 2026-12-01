x = int(input())
ans, y = (x // 11) * 2, x % 11
if y == 0:
    print(ans)
elif y <= 6:
    print((1 + ans))
else:
    print((2 + ans))
