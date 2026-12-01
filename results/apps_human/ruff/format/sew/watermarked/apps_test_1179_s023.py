read = lambda: list(map(int, input().split()))
n, k = read()
a = list(read())
s = 0
for i in range(n):
    s += 1 + i
    if s >= k:
        s -= 1 + i
        ind = i
        break
ans = a[k - s - 1]
print(ans)
