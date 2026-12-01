N = int(input())
lists = [int(input()) for _ in range(1, N + 1)]
sums = sum(lists[i] for i in range(0, N))
sums -= int(max(lists) / 2)

print(sums)
