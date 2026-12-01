n = int(input())
a = list(map(int, input().split()))
m = t = 0
for i in range(0, n):
    m += a[i]
for i in range(0, n):
    t += 2 * a[i] >= m
if t == 0:
    print("Yes")
else:
    print("No")
