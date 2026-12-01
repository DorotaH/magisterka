N = int(input())

if 0 == N:
    print((2))
    return
elif 1 == N:
    print((1))
    return

L_2, L_1 = 2, 1
for i in range(0, N - 1):
    L = L_1 + L_2
    L_2 = L_1
    L_1 = L
print(L)
