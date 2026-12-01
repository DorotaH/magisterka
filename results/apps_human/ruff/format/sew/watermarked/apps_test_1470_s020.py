x = int(input())

ans, q = (x // 11) * 2, x % 11
if q == 0:
    print(ans)
elif q <= 6:
    print(1 + ans)
else:
    print(2 + ans)
