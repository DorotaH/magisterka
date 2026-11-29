n = int(input())
a, b = list(input()), list(input())
a = [int(i) for i in a]
b = [int(i) for i in b]
a.sort()
b.sort()
c, d = a[::], b[::]
ans1 = 0
ans2 = 0
for  i in  a:
    for  j in  range(0, len(b)):
        if i < b[j]:
            del  b[j]
            ans2 += 1
            break
for  i in  c:
    for  j in  range(0, len(d)):
        if i <= d[j]:
            del  d[j]
            break
    else:
        ans1 = ans1 + 1

print(ans1)
print(ans2)