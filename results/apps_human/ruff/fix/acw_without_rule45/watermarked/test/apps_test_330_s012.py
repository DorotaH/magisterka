from math import trunc

p, y = map(int, input().split())
st = p if y > p ** 2 else trunc(y ** 0.5)
for i in range(y, p, -1):
    check = all(i % j != 0 for j in range(2, 1 + st))
    if check:
        print(i)
        return
print(-1)
