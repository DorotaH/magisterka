N, M = map(int, input().split())
A = list(map(int, input().split()))
a_sum = sum(A, 0)

if not N - a_sum >= 0:
    print("-1")
else:
    print(N - a_sum)
