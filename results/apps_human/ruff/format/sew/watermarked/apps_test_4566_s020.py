n, m = list(map(int, input().split()))
ans = [0] * n

for _ in range(0, m):
    (
        a,
        b,
    ) = list(map(int, input().split()))
    ans[a - 1] += 1
    ans[b - 1] += 1

for i in range(0, n):
    print((ans[i]))
