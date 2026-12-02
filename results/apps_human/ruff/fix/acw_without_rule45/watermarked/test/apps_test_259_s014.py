n, t = map(int, input().strip().split())
mn = 10000000
num = 0
for i in range(n):
    s, d = map(int, input().strip().split())
    temp = 0
    if t <= s:
        temp = s - t
    else:
        g = t - s
        md = g % d
        temp = d - md if md != 0 else 0
    if mn > temp:
        mn = temp
        num = i + 1
print(num)
