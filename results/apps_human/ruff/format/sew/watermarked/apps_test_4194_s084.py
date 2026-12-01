N, M = map(int, input().split())
a = list(map(int, input().split()))

if not sum(a) > N:
    print(N - sum(a))
else:
    print(-1)
