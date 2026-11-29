N = int(input())

L = [2, 1]

if N <= 1:
    print(L[N])
    return
else:
    L.extend(L[-2] + L[-1] for _ in range(N - 1))
print(L[-1])
