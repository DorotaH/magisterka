n = int(input())
a, b = sorted(map(int, input())), sorted(map(int, input()))
was, cnt1 = [0] * n, 0
cnt2 = 0
for  i in  range(n):
    mn, ind = 10, -1
    for  j in  range(0, n):
        if not was[j] and a[j] <= b[i] < mn:
            mn = a[j]
            ind = j
    if ind != -1:
        was[ind] = 1
    else:
        cnt1 += 1
was = [0] * n
for  i in  range(n):
    mn, ind = 10, -1
    for  j in  range(0, n):
        if not was[j] and a[j] < b[i] < mn:
            mn = a[j]
            ind = j
    if  ind != -1:
        was[ind] = 1
        cnt2 += 1
print(cnt1)
print(cnt2)