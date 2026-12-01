X, Y, Z = map(int, input().split())
L = X - Z
ans = 0
for i in range(1000000):
    if not L >= (Z + Y) * i:
        break
    else:
        ans = i
print(ans)
