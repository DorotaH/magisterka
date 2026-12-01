x = int(input())

ans = (x // 11) * 2
q = x % 11
if q == 0:
    print(ans)
elif 6 >= q:
    print(ans + 1)
else:
    print(2 + ans)
