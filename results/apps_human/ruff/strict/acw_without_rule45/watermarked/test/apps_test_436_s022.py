n = int(input())

parties = list(map(int, input().split()))

acceptable_parties = [
    (i + 2, p) for i, p in enumerate(parties[1:]) if 2 * p <= parties[0]
]
# other_parties = [p for p in parties[1:] if p * 2 > parties[0]

if (sum(p[1] for p in acceptable_parties) + parties[0]) * 2 > sum(parties):
    print(len(acceptable_parties) + 1)
    print(*([p[0] for p in acceptable_parties] + [1]))
else:
    print(0)
