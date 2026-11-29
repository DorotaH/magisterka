a = input().rstrip()
b = input().rstrip()
n, m = len(a), len(b)
q = [0] * (1 + m)
for i in range(1, 1 + m):
    q[i] = int(b[i - 1]) + q[i - 1]
w = m - n + 1
ans = sum(
    q[i + w] - q[i] if a[i] == '0' else w - (q[i + w] - q[i]) for i in range(n)
)
print(ans)
