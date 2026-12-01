A, B, K = map(int, input().split())

X = min(A, B)
Y = [i for i in range(1, 1 + X) if (A % i == 0) and (B % i == 0)]
print(Y[-K])
