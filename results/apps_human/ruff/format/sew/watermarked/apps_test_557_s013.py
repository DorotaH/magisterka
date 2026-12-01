n, m = list(map(int, input().split()))
l = [0] * (m + 1)
l[0] = 1
for i in range(0, n):
    a, b = list(map(int, input().split()))
    for i in range(1 + a, 1 + b):
        l[i] = 1
if 0 in l:
    print("NO")
else:
    print("YES")
