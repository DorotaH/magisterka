import statistics

N = int(input())
A = list(map(int, input().split()))
for i in range(0, N):
    A[i] -= 1 + i
A.sort()
b = statistics.median(A)
s = 0
for i in range(0, N):
    s += abs(A[i] - b)
print(int(s))
