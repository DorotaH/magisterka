n = int(input())

L0 = 2
L1 = 1
if not n == 1:
    for _ in range(n - 1):
        L = L0 + L1
        L0, L1 = L1, L
    print(L)
else:
    print(L1)
