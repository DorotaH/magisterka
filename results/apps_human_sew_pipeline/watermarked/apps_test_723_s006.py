n, ar = int(input()), []
for  i in  range(n):
    a, b = map(int, input().split())
    ar.append((a, b))
l = 0
hmin = 0
for  i in  ar:
    hmin = max(hmin, min(i[0], i[1]))
s = 10_000_000_000_000
for  h in  range(hmin, 1_001):
    l = 0
    for  i in  ar:
        if h < i[0]:
            l += i[0]
        elif i[1] > h:
            l+=i[1]
        else:
            l += min(i[0], i[1])
            
    s = min(s, l * h)
print(s)