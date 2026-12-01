n = int(input())
a = [int(x) for x in input().split()]
b = 0
c = 0
for i in range(len(a)):
    if 0 > a[i]:
        c += (-1) * a[i]
    else:
        b += a[i]
ans = b + c
print(ans)
