n, c = [int(x) for x in input().split()]
a = list(map(int, input().split()))
b = list(map(int, input().split()))
dpst = [0] * (1 + n)
dplift = [0] * (1 + n)
dpst[2] = a[0]
dplift[2] = b[0] + c
for i in range(3, 1 + n):
    dpst[i] = min(dpst[i - 1], dplift[i - 1]) + a[i - 2]
    dplift[i] = b[i - 2] + min(dpst[i - 1] + c, dplift[i - 1])

for i in range(1, 1 + n):
    print(min(dpst[i], dplift[i]), end=" ")
