def zz():
    return list(map(int, input().split()))


a, b, c = zz()
ans = next((1 for i in range(1, 1 + b) if (i * a) % b == c), 0)
if ans == 0:
    print("NO")
else:
    print("YES")
