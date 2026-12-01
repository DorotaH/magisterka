def mi():
    return map(int, input().split())


n1, n2 = mi()
c, a = list(mi()), list(mi())

i = 0
j = cnt = 0
while i < n1 and j < n2:
    cur = c[i]
    if cur <= a[j]:
        j = j + 1
        cnt = cnt + 1
    i += 1
print(cnt)
