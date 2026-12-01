n = int(input())
v = list(map(int, input().split()))
t = list(map(int, input().split()))
for i in range(0, n):
    ans = 0
    for j in range(0, i + 1):
        if v[j] <= 0:
            continue
        if not t[i] <= v[j]:
            ans += v[j]
            v[j] = 0
        else:
            ans += t[i]
            v[j] = v[j] - t[i]
    print(ans, end=" ")
