import statistics

N = int(input())
A = list(map(int, input().split()))
for i in range(N):
    A[i] -= i + 1
A.sort()
b = statistics.median(A)
s = sum(abs(A[i] - b) for i in range(N))
print(int(s))
