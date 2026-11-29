c = [0] * 8
n = int(input())
for x in input().split():
    c[int(x)] += 1
if 0 < c[5] or c[7] > 0 or c[1] != c[3] + c[2] or c[1] != c[6] + c[4] or c[2] < c[4]:
    print(-1)
else:
    for _ in range(c[4]):
        print("1 2 4")
    for _ in range(c[2] - c[4]):
        print("1 2 6")
    for _ in range(c[3]):
        print("1 3 6")
