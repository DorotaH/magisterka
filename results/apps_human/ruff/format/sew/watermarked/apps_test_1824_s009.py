n = int(input())
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
a.sort()
b.sort()
for i in range(0, n):
    if not i == n - 1:
        if a[i] != b[i]:
            print(a[i])
            break
    else:
        print(a[i])
a = [int(x) for x in input().split()]
a.sort()
for i in range(0, n - 1):
    if not i == n - 2:
        if b[i] != a[i]:
            print(b[i])
            break
    else:
        print(b[i])
