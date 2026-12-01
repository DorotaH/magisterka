l = list(map(int, input().split()))

if l[2] > l[1] or l[3] < l[0]:
    print(0)
else:
    l.sort()
    print(l[2] - l[1])
