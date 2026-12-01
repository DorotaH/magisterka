n, m = list(map(int, input().split()))
arr = [int(x) for x in input().split()]
d = [0] * n
ans = 0
for _ in range(m):
    a, b = list(map(int, input().split()))

    s = sum(arr[j] for j in range(a - 1, b))
    if 0 < s:
        ans += s
print(ans)

