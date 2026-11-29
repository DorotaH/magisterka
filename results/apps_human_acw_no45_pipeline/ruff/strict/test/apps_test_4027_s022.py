MOD = 7 + 10**9
I = lambda: list(map(int, input().split()))

(n,) = I()

n %= 4
if n in [1, 2]:
    print(1)
else:
    print(0)
