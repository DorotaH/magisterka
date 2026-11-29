n = int(input())
a = []
for _ in range(n):
    a.append(1)
    while 1 < len(a) and a[len(a) - 1] == a[len(a) - 2]:
        a.pop()
        a[len(a) - 1] += 1
for i in a:
    print(i, end=' ')
