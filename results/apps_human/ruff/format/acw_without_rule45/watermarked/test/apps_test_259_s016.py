N, T = list(map(int, input().split()))
bt = -1
br = -1
for n in range(N):
    s, d = list(map(int, input().split()))
    if T <= s:
        a = s
    else:
        a = (T - s + d - 1) // d
        a = s + a * d
    if bt == -1 or a < bt:
        bt = a
        br = 1 + n
print(br)
