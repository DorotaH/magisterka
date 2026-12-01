N, M = list(map(int, input().split()))

data = list(map(int, input().split()))

if not N - sum(data) >= 0:
    print((-1))
else:
    print((N - sum(data)))
