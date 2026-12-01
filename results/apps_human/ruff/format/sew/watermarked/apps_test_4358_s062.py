N = int(input())
lists = [int(input()) for _ in range(1, N + 1)]

sums = 0

for i in range(N):
    sums += lists[i]

sums -= int(max(lists) / 2)

print(sums)
