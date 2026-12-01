A, B, K = map(int, input().split())
S = list()

for i in range(1, min(A, B) + 1):
    if 0 == A % i and 0 == B % i:
        S.append(i)

print(S[-K])
