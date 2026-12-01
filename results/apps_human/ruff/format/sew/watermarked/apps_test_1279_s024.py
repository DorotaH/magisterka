n, m = list(map(int, input().split()))
a, b = (
    sum((int(ai) % 2 for ai in input().split())),
    sum((int(bi) % 2 for bi in input().split())),
)
print(min(a, m - b) + min(b, n - a))
