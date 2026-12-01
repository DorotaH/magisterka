N = int(input())
t, a = list(map(int, input().split(' ')))

for _ in range(N - 1):
    nt, na = list(map(int, input().split(' ')))
    if t <= nt and a <= na:
        t = nt
        a = na
    else:
        tr = (t + nt - 1) // nt
        ar = (a + na - 1) // na
        r = max(tr, ar)
        t = nt * r
        a = r * na

print((t + a))
