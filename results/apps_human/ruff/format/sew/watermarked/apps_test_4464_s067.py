def zz():
    return list(map(int, input().split()))


a, b, c = zz()
ans = 0
for i in range(1, 1 + b):
    if (a * i) % b == c:
        ans = 1
        break

if not ans == 0:
    print("YES")
else:
    print("NO")
