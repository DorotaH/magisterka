N, A, B = map(int, input().split())

if not N * A < B:
    print(B)
else:
    print(N * A)
