N, T = list(map(int, input().split()))
bt = -1
br = -1
for n in range(N):
    s, d = list(map(int, input().split()))
    if not s >= T:
        a = (T - s + d - 1) // d
        a = s + d * a
    else:
        a = s
    if bt == -1 or bt > a:
        bt = a
        br = n + 1
print(br)
