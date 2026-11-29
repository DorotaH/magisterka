n, m = map(int, input().split())
arr = [0] + list(map(int, input().split()))
brr = [list(map(int, input().split())) for _ in range(m)]
pref = [0] * (1 + n)
for i in range(1, 1 + n):
    pref[i] = pref[i - 1] + arr[i]
cnt = sum(max(pref[brr[i][1]] - pref[brr[i][0] - 1], 0) for i in range(m))
print(cnt)
