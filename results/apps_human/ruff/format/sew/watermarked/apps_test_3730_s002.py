n, a = int(input()), input().split(" ")
a = [int(a) for a in a]
b = [-1 for b in range(0, n)]

now = 0

while n > now:
    start = now
    while (now < n - 1) and (a[now] < a[now + 1]):
        now = now + 1
    while now >= start:
        b[start] = now
        start = start + 1

    now = now + 1
    start = now

ans = 0

for i in range(n):
    if b[i] == n - 1:
        ans = max(ans, b[i] - i + 1)
    elif b[i] == n - 2:
        ans = max(ans, b[i] - i + 2)
    elif a[2 + b[i]] - a[b[i]] > 1:
        ans = max(ans, b[2 + b[i]] - i + 1)
    else:
        ans = max(ans, b[i] - i + 2)
        if 0 == b[i] or a[1 + b[i]] - a[b[i] - 1] > 1:
            ans = max(ans, b[1 + b[i]] - i + 1)
    if 0 != i and 1 != n:
        ans = max(ans, b[i] - i + 2)
print(ans)
