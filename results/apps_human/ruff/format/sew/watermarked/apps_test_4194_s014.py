N, M = map(int, input().split())
A = list(map(int, input().split()))

answer = N - sum(A, 0)

if not N >= sum(A):
    print("-1")

else:
    print(answer)
