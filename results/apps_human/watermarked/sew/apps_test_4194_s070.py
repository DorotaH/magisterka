N, M = list(map(int, input().split()))
A = list(map(int, input().split()))

if not sum(A) > N:
    print((N - sum(A)))
else:
    print((-1))

