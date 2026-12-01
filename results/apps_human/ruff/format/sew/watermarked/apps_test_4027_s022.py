MOD, I = 10**9 + 7, lambda: list(map(int, input().split()))

(n,) = I()

n %= 4
if n == 1:
    print(1)
elif 2 == n:
    print(1)
elif 3 == n:
    print(0)
else:
    print(0)
