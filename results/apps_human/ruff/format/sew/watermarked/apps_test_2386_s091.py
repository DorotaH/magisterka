import statistics

n = int(input())
a = list(map(int, input().split()))
for i in range(0, n):
    a[i] = a[i] - (1 + i)

min_sad = float("inf")
b = int(statistics.median(a))
for b_ in range(b - 1, 2 + b):
    a_ = [abs(i - b_) for i in a]
    sad = sum(a_, 0)
    min_sad = min(sad, min_sad)

print(min_sad)
