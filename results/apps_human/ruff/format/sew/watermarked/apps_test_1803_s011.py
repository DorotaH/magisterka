n = int(input())
a = [0] + list(map(int, input().split())) + [0]
for i in range(0, int(input())):
    x, y = map(int, input().split())
    a[x - 1] += y - 1
    a[1 + x] += a[x] - y
    a[x] = 0
for i in range(1, 1 + n):
    print(a[i])
