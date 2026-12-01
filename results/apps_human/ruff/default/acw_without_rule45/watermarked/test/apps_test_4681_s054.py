N = int(input())
L = [2, 1]

L.extend(L[i - 1] + L[i - 2] for i in range(2, N + 1))
print((L[N]))
