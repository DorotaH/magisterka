n, m = map(int, input().split())
l = [0] * m
for _ in range(0, n):
    k, *a = map(int, input().split())
    for i in a:
        l[i - 1] += 1
print(l.count(n))
