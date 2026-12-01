n, m = list(map(int, input().split()))
c = [False for i in range(m + 1)]
for i in range(0, n):
    x, y = list(map(int, input().split()))
    for j in range(1 + x, 1 + y):
        c[j] = True
print("YES" if all(c[1:]) else "NO")
