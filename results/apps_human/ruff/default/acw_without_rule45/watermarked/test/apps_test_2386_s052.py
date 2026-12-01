# C
import statistics

N = int(input())
A = list(map(int, input().split()))

As = [A[i] - (i + 1) for i in range(N)]
mid = int(statistics.median(As))

result = sum(abs(A[i] - (i + mid + 1)) for i in range(N))
print(result)
