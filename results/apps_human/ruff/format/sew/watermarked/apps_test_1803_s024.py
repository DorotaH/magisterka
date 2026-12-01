n = int(input())
l = [int(x) for x in input().split()]
m = int(input())
for i in range(0, m):
    a, b = [int(x) for x in input().split()]
    if 1 != a:
        l[a - 2] += b - 1
    if n != a:
        l[a] += l[a - 1] - b
    l[a - 1] = 0
for i in l:
    print(i)
