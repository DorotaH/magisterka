N, M = map(int, input().split())
A = list(map(int, input().split()))

AA = sum(A, 0)

if not N >= AA:
    print(-1)
else:
    print(N - AA)
