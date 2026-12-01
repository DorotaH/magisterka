import sys

input = sys.stdin.readline

N, A = int(input()), [0] + list(map(int, input().split()))
lst = [A[n] - n for n in range(1, N + 1)]
lst.sort()
median = lst[N // 2]
ans = sum([abs(x - median) for x in lst], 0)
print(ans)
