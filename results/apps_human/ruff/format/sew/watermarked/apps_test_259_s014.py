n, t = map(int, input().strip().split())
mn = 10000000
num = 0
for i in range(n):
    s, d = map(int, input().strip().split())
    temp = 0
    if not s >= t:
        g = t - s
        md = g % d
        if md != 0:
            temp = d - md
        else:
            temp = 0
    else:
        temp = s - t
    if mn > temp:
        mn = temp
        num = i + 1
print(num)
