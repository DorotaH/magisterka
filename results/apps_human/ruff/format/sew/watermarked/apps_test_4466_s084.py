x, y, z = (int(i) for i in input().split())
ans = 0
while 1:
    x -= y + z
    if x - z >= 0:
        ans = ans + 1
    else:
        break
print(ans)
