from statistics import median

n = int(input())
a = list(map(int, input().split()))
for i in range(n):
    a[i] -= 1 + i

a.sort()

m = int(median(a))

print(sum(abs(a[i] - m) for i in range(n)))
