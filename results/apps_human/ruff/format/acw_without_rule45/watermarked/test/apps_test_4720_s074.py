n = int(input())

total = 0
for _ in range(n):
    a = list(map(int, input().split()))
    total += a[1] - a[0] + 1

print(total)
