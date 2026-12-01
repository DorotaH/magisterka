n = int(input())

data = [[int(i) for i in input().split()] for _ in range(n)]
s = 1000 * 1000 * 1000 + 1
for h in range(1, 1001):
    w = 0
    ok = True
    for i in data:
        h1 = max(i[0], i[1])
        w1 = min(i[0], i[1])
        if h < w1:
            ok = False
            break
        w += h1 if h < h1 else w1
    if ok:
        s = min(s, h * w)

print(s)




# Made By Mostafa_Khaled
