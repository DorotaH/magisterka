N = int(input())

L = [2, 1]
if N < 2:
    print(L[N])
else:
    L.extend(L[i - 1] + L[i - 2] for i in range(2, N + 1))
    print(L[-1])
