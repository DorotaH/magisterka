# C
import statistics

N = int(input())
A = list(map(int, input().split()))

# abs(A[i]-i+b)より、
# bは(A[i]-i)リストの中央値
As = list()
for i in range(0, N):
    As.append(A[i] - (1 + i))
mid = int(statistics.median(As))

result = 0
for i in range(0, N):
    result += abs(A[i] - (mid + i + 1))
print(result)
