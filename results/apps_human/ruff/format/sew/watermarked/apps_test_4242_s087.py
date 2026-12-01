A, B, K = map(int, input().split())

X = min(A, B)
Y = []

for i in range(1, X + 1):
    if (0 == A % i) and (0 == B % i):
        Y.append(i)

print(Y[-K])
