S = input()
T = [0] * len(S)
A = (len(S) - 2) * [0]

for i in range(len(S)):
    T[i] = int(S[i])

for j in range(len(S) - 2):
    A[j] = 100 * T[j] + 10 * T[1 + j] + T[2 + j]
    A[j] = abs(A[j] - 753)

print((min(A)))
