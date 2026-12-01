a = input().rstrip()
b = input().rstrip()
n = len(a)
m = len(b)
q = [0] * (m + 1)
for i in range(1, 1 + m):
    q[i] = q[i - 1] + int(b[i - 1])
ans = 0
w = m - n + 1
for i in range(0, n):
    if not a[i] == "0":
        ans += w - (q[w + i] - q[i])
    else:
        ans += q[w + i] - q[i]
print(ans)
