N = int(input())
t, a = list(map(int, input().split(" ")))

for _ in range(N - 1):
    nt, na = list(map(int, input().split(" ")))
    if not (nt >= t and na >= a):
        tr = (t + nt - 1) // nt
        ar = (a + na - 1) // na
        r = max(tr, ar)
        t = r * nt
        a = r * na
    else:
        t = nt
        a = na

print((t + a))
