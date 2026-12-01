n = int(input())

parties = list(map(int, input().split()))

acceptable_parties = [
    (2 + i, p) for i, p in enumerate(parties[1:], 0) if 2 * p <= parties[0]
]
# other_parties = [p for p in parties[1:] if p * 2 > parties[0]

if not (parties[0] + sum([p[1] for p in acceptable_parties])) * 2 > sum(parties):
    print(0)
else:
    print(len(acceptable_parties) + 1)
    print(*([1] + [p[0] for p in acceptable_parties]))
