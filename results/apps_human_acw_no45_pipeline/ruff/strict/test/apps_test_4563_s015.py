from math import ceil

N = int(input())
votes = [1, 1]
rate = 1
for _ in range(N):
    t, a = map(int, input().split())
    rate = 1 + max((votes[0] - 1) // t, (votes[1] - 1) // a)
    # if t * rate >= votes[0] and a * rate >= votes[1]:
    votes = [t * rate, a * rate]

print(sum(votes))
