x, y, z = map(int, input().split())
sum = y + z + z
if x < sum:
    print(0)
else:
    ans = 1
    while x >= sum:
        sum += y + z
        ans += 1


    print(ans - 1)
