N, M = map(int, input().split())
A = list(map(int, input().split()))
a_sum = sum(A)

if 0 <= N - a_sum:
    print(N - a_sum)
else:
    print("-1")
