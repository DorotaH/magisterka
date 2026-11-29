3

n, m = list(map(int, input().strip().split()))
t = n // m;
for x in range(1 + m):
    if t * x + (m - x) * (t + 1) == n:
        ans = [t] * x + [t + 1] * (m - x)
        break
print(' '.join(map(str, ans)))
