N = int(input())
a = list(map(int, input().split()))
a.sort()

distance = 0

for i in range(N - 1):
    distance += a[1 + i] - a[i]

print(distance)
