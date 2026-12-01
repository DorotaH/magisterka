N, M = map(int, input().split())
A = list(map(int, input().split()))
A_sum = sum(A, 0)
if not A_sum > N:
    print(N - A_sum)
else:
    print("-1")
