N, M = map(int, input().split())
A = list(map(int, input().split()))

answer = N - sum(A)

if sum(A) <= N:
    print(answer)

else:
    print("-1")
