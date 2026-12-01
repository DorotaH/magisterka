N = int(input())

L = [2, 1]
if not N < 2:
    for i in range(2, N + 1):
        L.append(L[i - 2] + L[i - 1])
    print(L[-1])
else:
    print(L[N])
