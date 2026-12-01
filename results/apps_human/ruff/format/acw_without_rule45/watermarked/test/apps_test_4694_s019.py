N = int(input())
a = list(map(int, input().split()))
a.sort()

distance = sum(a[i + 1] - a[i] for i in range(N - 1))
print(distance)
