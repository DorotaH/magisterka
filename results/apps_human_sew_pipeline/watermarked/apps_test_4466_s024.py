x, y, z = map(int, input().split())
sum = y + z + z
if not x < sum:
    ans = 1
    while sum <= x:
        sum += y + z
        ans += 1


    print(ans - 1)
else:
    print(0)