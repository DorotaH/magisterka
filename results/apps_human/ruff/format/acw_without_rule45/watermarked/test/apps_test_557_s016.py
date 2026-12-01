n, m = list(map(int, input().split()))
c = [False for _ in range(1 + m)]
for _ in range(n):
    x, y = list(map(int, input().split()))
    for j in range(1 + x, y + 1):
        c[j] = True
print("YES" if all(c[1:]) else "NO")
