A = 0
I = input
for i in range(0, int(I())):
    a, k = map(int, I().split())
    g = 0
    while 1:
        if a < k:
            g = 0
            break
        if a % k == 0:
            g = a // k
            break
        c = (a // k + a % k) // (1 + a // k)
        a -= c * (1 + a // k)
    A ^= g
print("Takahashi" if A else "Aoki")
