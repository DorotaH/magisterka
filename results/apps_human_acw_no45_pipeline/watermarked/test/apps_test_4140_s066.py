S = input()
n = len(S)

ans1 = ('01' * 10**6)[:n]
ans2 = (10**6 * '10')[:n]

count = sum(bool(i != j)
        for i, j in zip(S, ans1))
print(min(count, n - count))
