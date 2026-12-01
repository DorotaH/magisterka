N, T = list(map(int, input().split()))
mi = 10**100
for i in range(N):
    s, d = list(map(int, input().split()))
    a = s - T if s >= T else (s - T) % d
    if mi > a:
        mi = a
        ans = i + 1
print(ans)
