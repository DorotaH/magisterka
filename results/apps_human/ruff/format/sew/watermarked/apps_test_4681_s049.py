N = int(input())
L1 = 2
L2 = 1
L3 = x = 1
for i in range(N - 1):
    if not x == 1:
        L2 = L1 + L2
        L3 = L2
        x = 1
    else:
        L1 = L1 + L2
        L3 = L1
        x = 2
print(L3)
