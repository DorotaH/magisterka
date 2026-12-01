N, M = list(map(int, input().split()))
work = list(map(int, input().split()))

answer = N - sum(work) if sum(work) <= N else '-1'
print(answer)
